#!/usr/bin/env node
// Parse snapshots without importing or executing the reviewed application.
const fs = require('node:fs');
const path = require('node:path');

function extract(ts, filename, text) {
  const fullPath = path.resolve(filename);
  const source = ts.createSourceFile(fullPath, text, ts.ScriptTarget.Latest, true, ts.getScriptKindFromFileName(filename));
  if (source.parseDiagnostics.length) throw new Error(`Sintaxe inválida em ${filename}.`);
  const options = {noEmit: true, noResolve: true, noLib: true, allowJs: true, target: ts.ScriptTarget.ESNext, jsx: ts.JsxEmit.Preserve};
  const host = ts.createCompilerHost(options);
  host.getSourceFile = name => name === fullPath ? source : undefined;
  host.fileExists = name => name === fullPath;
  host.readFile = name => name === fullPath ? text : undefined;
  const checker = ts.createProgram([fullPath], options, host).getTypeChecker();
  const blocks = new Map();
  const counts = new Map();
  const positions = new Set();
  const nodes = [];
  const aliases = new Map();
  const isTest = /(?:\.(?:test|spec)\.|(?:^|\/)(?:__tests__|tests)\/)/.test(filename);
  const hooks = new Set(['beforeEach', 'afterEach', 'beforeAll', 'afterAll']);

  function callParts(node) {
    if (ts.isIdentifier(node)) return [aliases.get(node.text) || node.text];
    if (ts.isPropertyAccessExpression(node)) return [...callParts(node.expression), node.name.text];
    if (ts.isCallExpression(node)) return callParts(node.expression);
    return [];
  }

  function bindingNames(node) {
    if (ts.isIdentifier(node)) return [node.text];
    if (ts.isObjectBindingPattern(node) || ts.isArrayBindingPattern(node)) {
      return node.elements.flatMap(item => ts.isBindingElement(item) ? bindingNames(item.name) : []);
    }
    return [];
  }

  function isHook(statement) {
    if (!ts.isExpressionStatement(statement) || !ts.isCallExpression(statement.expression)) return false;
    const parts = callParts(statement.expression.expression);
    return hooks.has(parts.at(-1)) || (['vi', 'jest'].includes(parts[0]) && ['mock', 'doMock'].includes(parts[1]));
  }

  function declaration(node) {
    let current = node;
    while (current.parent && !ts.isSourceFile(current.parent)) {
      if (ts.isVariableStatement(current) || ts.isFunctionDeclaration(current) || ts.isClassDeclaration(current) ||
          ts.isInterfaceDeclaration(current) || ts.isTypeAliasDeclaration(current) || ts.isEnumDeclaration(current)) return current;
      current = current.parent;
    }
    return current;
  }

  function dependencies(primary, fixtures) {
    const definitions = new Map();
    const queue = [primary, ...fixtures];
    for (const fixture of fixtures) if (fixture !== primary) definitions.set(fixture.pos, fixture);
    while (queue.length) {
      const owner = queue.shift();
      function visit(node) {
        if (ts.isIdentifier(node)) {
          for (const found of checker.getSymbolAtLocation(node)?.declarations || []) {
            if (found.getSourceFile() !== source || (found.pos >= owner.pos && found.end <= owner.end)) continue;
            const statement = declaration(found);
            if (ts.isSourceFile(statement) || statement === primary ||
                (statement.pos <= primary.pos && statement.end >= primary.end)) continue;
            if (!definitions.has(statement.pos)) {
              definitions.set(statement.pos, statement);
              queue.push(statement);
            }
          }
        }
        ts.forEachChild(node, visit);
      }
      visit(owner);
    }
    return [...definitions.values()].sort((a, b) => a.pos - b.pos)
      .map(node => ({path: filename, code: node.getText(source)}));
  }

  function add(node, kind, name, family, fixtures = []) {
    if (positions.has(node.getStart(source))) return;
    positions.add(node.getStart(source));
    nodes.push(node);
    const base = `${kind}:${name}`;
    const occurrence = (counts.get(base) || 0) + 1;
    counts.set(base, occurrence);
    blocks.set(`${base}:${occurrence}`, {kind, name, family, code: node.getText(source),
      start_line: source.getLineAndCharacterOfPosition(node.getStart(source)).line + 1,
      context: dependencies(node, fixtures.filter(item => item !== node))});
  }

  for (const statement of source.statements) {
    if (ts.isImportDeclaration(statement)) {
      for (const element of statement.importClause?.namedBindings?.elements || []) {
        if (ts.isImportSpecifier(element)) aliases.set(element.name.text, element.propertyName?.text || element.name.text);
      }
    }
  }
  const globalFixtures = isTest ? source.statements.filter(isHook) : [];
  function visitTests(node, suites, fixtures) {
    if (ts.isCallExpression(node)) {
      const parts = callParts(node.expression);
      const callback = node.arguments.find(item => ts.isArrowFunction(item) || ts.isFunctionExpression(item));
      if (callback && hooks.has(parts.at(-1))) {
        const statement = ts.isExpressionStatement(node.parent) ? node.parent : node;
        add(statement, 'fixture', [...suites, parts.join('.')].join(' / '), 'code', fixtures);
        return;
      }
      if (callback && (parts.includes('describe') || parts[0] === 'suite')) {
        const title = node.arguments[0]?.getText(source) || '<suite>';
        const scoped = [...fixtures, ...(callback.body.statements || []).filter(isHook)];
        ts.forEachChild(callback.body, child => visitTests(child, [...suites, title], scoped));
        return;
      }
      if (callback && ['it', 'test'].includes(parts[0]) && !parts.includes('step')) {
        const title = node.arguments[0]?.getText(source) || '<test>';
        add(node, 'test', [...suites, title].join(' / '), 'test', fixtures);
        return;
      }
    }
    ts.forEachChild(node, child => visitTests(child, suites, fixtures));
  }
  if (isTest) visitTests(source, [], globalFixtures);

  for (const statement of source.statements) {
    if (ts.isImportDeclaration(statement) || ts.isExportDeclaration(statement) || ts.isEmptyStatement(statement)) continue;
    if (ts.isFunctionDeclaration(statement) || ts.isClassDeclaration(statement)) {
      add(statement, ts.isClassDeclaration(statement) ? 'class' : 'function', statement.name?.text || '<default>', 'code');
    } else if (ts.isVariableStatement(statement)) {
      const names = statement.declarationList.declarations.flatMap(item => bindingNames(item.name));
      const callable = statement.declarationList.declarations.some(item => item.initializer &&
        (ts.isArrowFunction(item.initializer) || ts.isFunctionExpression(item.initializer) || ts.isClassExpression(item.initializer)));
      add(statement, callable ? 'function' : 'binding', names.join(',') || '<binding>', 'code');
    } else if (ts.isInterfaceDeclaration(statement) || ts.isTypeAliasDeclaration(statement) || ts.isEnumDeclaration(statement)) {
      add(statement, 'contract', statement.name.text, 'contract');
    } else {
      const containsTest = nodes.some(node => node.pos >= statement.pos && node.end <= statement.end);
      if (!isTest || !containsTest) add(statement, 'statement', ts.SyntaxKind[statement.kind], 'code');
    }
  }
  return blocks;
}

function main() {
  const input = JSON.parse(fs.readFileSync(0, 'utf8'));
  let ts;
  try {
    ts = require(input.typescript_module || require.resolve('typescript', {paths: [input.repo]}));
  } catch {
    return {files: input.files.map(file => ({path: file.path, status: 'blocked',
      error: 'SDK TypeScript ausente; instale-o fora do projeto e informe --typescript-module.'}))};
  }
  const files = input.files.map(file => {
    try {
      const before = extract(ts, file.path, file.before);
      const after = extract(ts, file.path, file.after);
      const units = [];
      for (const key of new Set([...before.keys(), ...after.keys()])) {
        const left = before.get(key), right = after.get(key);
        if (left && right && left.code === right.code) continue;
        units.push({...right || left, id: `${file.path}::${key}`, path: file.path,
          previous_code: left?.code || null, change: !right ? 'deleted' : !left ? 'added' : 'modified'});
      }
      return {path: file.path, status: 'collected', units};
    } catch (error) {
      return {path: file.path, status: 'blocked', error: error.message};
    }
  });
  return {parser: `typescript@${ts.version}`, files};
}

try {
  process.stdout.write(JSON.stringify(main()));
} catch {
  process.exitCode = 1;
}

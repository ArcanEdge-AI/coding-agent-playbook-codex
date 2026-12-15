// Use the project's existing compiler. Never download a tool during a check.
const fs = require("node:fs");
const ts = require(require.resolve("typescript", {paths: [process.cwd()]}));
const results = Object.create(null);
for (const file of JSON.parse(fs.readFileSync(0, "utf8"))) {
  const source = fs.readFileSync(file, "utf8");
  const tree = ts.createSourceFile(file, source, ts.ScriptTarget.Latest, true);
  const issue = tree.parseDiagnostics[0];
  if (issue) throw Error(file + ": " + ts.flattenDiagnosticMessageText(issue.messageText, " "));
  const events = results[file] = [];
  const seen = new Set();
  function comment(range) {
    if (seen.has(range.pos)) return;
    seen.add(range.pos);
    const line = tree.getLineAndCharacterOfPosition(range.pos).line;
    const body = source.slice(range.pos, range.end).replace(/^\/[*\/]|\*\/$/g, "").trim();
    events.push([line + 1, "comment", body, source.split("\n")[line].trim()]);
  }
  function visit(node) {
    for (const r of ts.getLeadingCommentRanges(source, node.pos) || []) comment(r);
    for (const r of ts.getTrailingCommentRanges(source, node.end) || []) comment(r);
    let target;
    if (ts.isImportDeclaration(node) || ts.isExportDeclaration(node)) target = node.moduleSpecifier;
    if (ts.isExternalModuleReference(node)) target = node.expression;
    if (ts.isImportTypeNode(node)) target = node.argument.literal;
    if (ts.isCallExpression(node) && (node.expression.kind === ts.SyntaxKind.ImportKeyword ||
        node.expression.getText(tree) === "require")) target = node.arguments[0];
    if (target && ts.isStringLiteralLike(target)) {
      events.push([tree.getLineAndCharacterOfPosition(node.getStart(tree)).line + 1,
        "import", target.text, node.getText(tree)]);
    }
    ts.forEachChild(node, visit);
  }
  visit(tree);
}
process.stdout.write(JSON.stringify(results));

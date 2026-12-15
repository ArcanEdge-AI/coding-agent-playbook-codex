//go:build ignore

package main

import (
	"encoding/json"
	"go/ast"
	"go/parser"
	"go/token"
	"os"
	"strconv"
	"strings"
)

func must(e error) {
	if e != nil {
		panic(e)
	}
}
func main() {
	var paths []string
	must(json.NewDecoder(os.Stdin).Decode(&paths))
	rows := map[string][][4]any{}
	for _, path := range paths {
		data, err := os.ReadFile(path)
		must(err)
		lines := strings.Split(string(data), "\n")
		set := token.NewFileSet()
		f, err := parser.ParseFile(set, path, data, parser.ParseComments|parser.SkipObjectResolution)
		must(err)
		rows[path] = nil
		add := func(n ast.Node, kind, body string) {
			line := set.PositionFor(n.Pos(), false).Line
			rows[path] = append(rows[path], [4]any{line, kind, body, strings.TrimSpace(lines[line-1])})
		}
		for _, spec := range f.Imports {
			target, err := strconv.Unquote(spec.Path.Value)
			must(err)
			add(spec, "import", target)
		}
		for _, group := range f.Comments {
			for _, c := range group.List {
				add(c, "comment", strings.TrimSpace(strings.TrimSuffix(c.Text[2:], "*/")))
			}
		}
	}
	must(json.NewEncoder(os.Stdout).Encode(rows))
}

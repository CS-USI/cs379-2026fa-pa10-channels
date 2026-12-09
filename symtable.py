# PA 5 dependency: paste in YOUR OWN completed PA 4 symtable.py here.
#
# Complete Environment and check_program below. See
# PA_04_The_USILang_Symbol_Table.md, Part B, for the full requirements.


from parser import Assignment, BinOp, Declaration, Number, Program, Variable


class SemanticError(Exception):
    pass


class Environment:
    def __init__(self, parent=None):
        self.parent = parent
        self._names = {}  # name -> declaration line, THIS scope only

    def define(self, name, line):
        # Store name -> line in THIS scope. Raise SemanticError if `name`
        # is already defined in THIS scope (not a parent scope --
        # shadowing a parent name is allowed).
        # TODO
        raise NotImplementedError

    def resolve(self, name):
        # Look up `name` in this scope, then climb `parent` links.
        # Return the declaration line, or raise SemanticError if not
        # found anywhere in the chain.
        # TODO
        raise NotImplementedError


def check_program(ast):
    # Walk `ast.statements` in order, using one top-level Environment.
    # For a Declaration: resolve every Variable in its expr BEFORE
    # defining the new name (so `let x = x;` fails as use-before-decl).
    # For an Assignment: resolve the assigned-to name, then resolve
    # every Variable in its expr. Errors must surface at the first
    # offending statement, not be collected and reported together.
    # TODO
    raise NotImplementedError

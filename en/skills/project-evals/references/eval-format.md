# Case Format and Example

This is a light convention of these project skills, not a mandatory OpenAI format. Write business descriptions in the project's language and do not renumber existing IDs.

## Suite

`evals/FNNN.json` represents one Feature, `evals/product.json` selected gates across Features.

| Field | Meaning |
|---|---|
| `schema_version` | always the integer `1` |
| `scope` | a Feature ID such as `F001`, or `product` |
| `sources` | array of document paths relative to the project, including PRD, Product Spec and the related Feature Spec; Map / shared Spec when needed |
| `product_contracts` | product only: the PSC that must be verified in combination this time, taken from the product-level gates of the Product Spec |
| `cases` | non-empty array of cases |
| `checks` | array of check definitions; may be empty while designing |

The validator decides ownership by frontmatter: the PRD defines `AC-NNN`, a Feature Spec defines `AC-FNNN-NNN` matching its own `feature`, and the Product Spec defines `PSC-NNN` in the first column of its index table. AC must be headings; mentions in text and examples in code blocks do not count. Supporting sources such as Map and shared Spec only add context and input tracking; they neither repeat definitions nor extend the acceptance IDs.
When binding, formal sources must be confirmed / ready. Supporting material that declares a status must be confirmed too; without a status it does not become a confirmed contract by being referenced. A Feature suite covers all AC in its Feature's source documents, the product suite covers the declared `product_contracts`. Whether the PSC selection is sufficient still needs a review against the Product Spec.

## Cases and Checks

A case requires `id`, `title`, `source_ac`, `given`, `when`, a non-empty string array `expected`, and `check_ref`. `source_ac` links at least one defined AC. A product case also needs `source_psc` with PSC selected in this suite.

- Feature case IDs look like `EV-F001-001`, product ones like `EV-PRODUCT-001`.
- `check_ref` is an ID from the `checks` of this suite, or JSON `null` while unbound.
- Check IDs are unique within the suites of one run, for example `F001-export-behavior`, and can be used directly as check names for maintenance.
- Every check has `id`, `method` and `inputs`. `command` needs a non-empty `argv` array, `manual` needs the two non-empty strings `procedure` and `evidence`.
- `inputs` lists code, tests, data and configuration and may contain folders (all their content counts). These paths must exist inside the project for the binding check; whether the list is complete still needs the Agent's review. The validator adds suite and sources to `effective_inputs` automatically.
- No passwords or tokens in check definitions. When credentials are needed, follow the project's authorization and injection method.

The following order export is a hypothetical example, not a business rule approved by a customer. It passes validation only after the paths match a real project:

```json
{
  "schema_version": 1,
  "scope": "F001",
  "sources": [
    "docs/PRD.md",
    "docs/specs/product-spec.md",
    "docs/specs/F001-export/spec.md"
  ],
  "cases": [
    {
      "id": "EV-F001-001",
      "title": "Export the current filter result",
      "source_ac": ["AC-F001-001"],
      "given": "O-001 and O-003 are waiting for delivery, O-002 is completed; the user may export",
      "when": "filter by waiting for delivery, then export",
      "expected": ["the exported orders are exactly O-001 and O-003", "every order appears once"],
      "check_ref": null
    }
  ],
  "checks": []
}
```

Once project and test exist, change `check_ref` to `F001-export-behavior` and add:

```json
{
  "id": "F001-export-behavior",
  "method": "command",
  "argv": ["python3", "backend/tests/check_export.py"],
  "inputs": ["backend/export.py", "backend/tests/check_export.py", "backend/tests/fixtures/orders.json"]
}
```

The test must really trigger the export and compare the result; writing down argv is no evidence of behavior. When one command covers several cases, its output or report must be traceable case by case, and the group does not pass when a necessary case did not run.

## Changes and Scope

When an expectation conflicts with its source, resolve the contract first; the current output of the code is not the standard answer. When only the implementation changes, update only bindings and related inputs. When business behavior changes, update the upstream contract first, then the cases. Keep the version old verification records apply to.

`--suite` on the command line limits the scope of this run and can be repeated; other Features are not run or checked recursively. Full acceptance requires selecting all related suites explicitly and checking the overall scope.

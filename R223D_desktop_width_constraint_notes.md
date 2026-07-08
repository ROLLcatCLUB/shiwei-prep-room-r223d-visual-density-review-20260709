# R223D Desktop Width Constraint Notes

## Constraint Assumption

The future workbench must fit inside an R97B-like prep-room carrier where the central lesson canvas is the primary reading area. R223D does not measure real DOM widths and does not modify R97B.

## Static Width Rules

| Area | Width Priority | Static Rule |
| --- | --- | --- |
| Prep canvas | highest | must remain the widest and most readable region |
| Mode rail | low height | compact top rail, not a large landing header |
| Source/gap rail | flexible | collapsed by default; expands only on demand |
| Binding preview | flexible | closed until component focus; selected component only |
| Component strip | medium | horizontal or compact cards; must not push prep canvas below fold |
| Bottom input | lowest | short local note field, visually subordinate |

## Risk Thresholds

```text
If prep canvas loses dominance, layout fails.
If quick mode requires scrolling through side rails before reading lesson, layout fails.
If bottom input visually resembles chat composer, layout fails.
```

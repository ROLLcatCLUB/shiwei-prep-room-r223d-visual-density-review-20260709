import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent
checks=[]
def check(name, cond, detail=''):
    checks.append({'name':name,'passed':bool(cond),'detail':detail})
policy=json.loads((ROOT/'R223D_default_collapse_expand_policy.json').read_text(encoding='utf-8'))
check('stage_id', policy.get('stage_id')=='1013R_R223D_STATIC_VISUAL_DENSITY_AND_CARRIER_REVIEW')
check('ui_false', policy.get('ui_implementation') is False)
check('r97b_false', policy.get('r97b_modified') is False)
for item in ['prep_canvas','focused_section_card','current_component_suggestion_strip']:
    check(f'default open: {item}', item in policy.get('default_open', []))
for item in ['ordinary_source_assumptions','ordinary_material_gaps','non_selected_component_bindings','full_reasoning_chain']:
    check(f'default collapsed: {item}', item in policy.get('default_collapsed', []))
for item in ['high_risk_confirmation','selected_mode','focused_section_title','evidence_bottom_line']:
    check(f'always visible: {item}', item in policy.get('always_visible_until_resolved', []))
guards=policy.get('density_guards', {})
check('daily max 3', guards.get('max_components_daily')==3)
check('quick max 2', guards.get('max_components_quick')==2)
check('binding selected only', guards.get('binding_preview_policy')=='selected_component_only')
check('gaps folded', guards.get('ordinary_gap_policy')=='folded_by_default')
required_files=['R223D_visual_density_review.md','R223D_default_collapse_expand_policy.md','R223D_carrier_layout_options.md','R223D_desktop_width_constraint_notes.md','R223D_quick_mode_3_minute_readability_check.md','R223D_component_strip_density_check.md','R223D_bottom_input_non_chat_visual_policy.md','R223D_static_visual_mock_description.md','R223D_report.md','README_FOR_GPT_REVIEW.md']
for f in required_files:
    check(f'file exists: {f}', (ROOT/f).exists())
visual=(ROOT/'R223D_visual_density_review.md').read_text(encoding='utf-8')
for phrase in ['PASS_WITH_COLLAPSE_POLICY_REQUIRED','prep canvas + focused section card + current component suggestion strip','ordinary source assumptions','selected component binding preview only','Quick mode remains readable within 3 minutes']:
    check(f'visual contains: {phrase}', phrase in visual)
collapse=(ROOT/'R223D_default_collapse_expand_policy.md').read_text(encoding='utf-8')
for phrase in ['Default Open','Default Collapsed','Always Visible Until Resolved','Open On Focus']:
    check(f'collapse contains: {phrase}', phrase in collapse)
carrier=(ROOT/'R223D_carrier_layout_options.md').read_text(encoding='utf-8')
for phrase in ['Option A','Option B','Option C','Option D','DEFAULT_STATIC_DIRECTION = Option B','R97B remains a future carrier reference only']:
    check(f'carrier contains: {phrase}', phrase in carrier)
quick=(ROOT/'R223D_quick_mode_3_minute_readability_check.md').read_text(encoding='utf-8')
for phrase in ['quick mode shows 3-5 lesson steps first','component count max 2','binding preview closed until component focus','Quick mode: 有趣的纸印']:
    check(f'quick contains: {phrase}', phrase in quick)
strip=(ROOT/'R223D_component_strip_density_check.md').read_text(encoding='utf-8')
for phrase in ['daily_prep max_visible_components = 3','quick_prep max_visible_components = 2','Showing 12 component buttons','does not obscure the focused section card']:
    check(f'strip contains: {phrase}', phrase in strip)
bottom=(ROOT/'R223D_bottom_input_non_chat_visual_policy.md').read_text(encoding='utf-8')
for phrase in ['not a chat composer','lower visual weight than prep canvas','add note / add local constraint','Forbidden Placeholder Examples']:
    check(f'bottom contains: {phrase}', phrase in bottom)
mock=(ROOT/'R223D_static_visual_mock_description.md').read_text(encoding='utf-8')
for phrase in ['Default View','Component Focus View','Quick Mode View','does not modify R97B']:
    check(f'mock contains: {phrase}', phrase in mock)
report=(ROOT/'R223D_report.md').read_text(encoding='utf-8')
for phrase in ['DENSITY_DECISION = PASS_WITH_COLLAPSE_POLICY_REQUIRED','R223_FORMAL_UI = BLOCKED','R97B / UI / runtime / prompt / model / db = UNTOUCHED']:
    check(f'report contains: {phrase}', phrase in report)
result={'passed':all(c['passed'] for c in checks),'check_count':len(checks),'failed':sum(1 for c in checks if not c['passed']),'failed_checks':[c for c in checks if not c['passed']]}
(ROOT/'validate_1013R_R223D_static_visual_density_result.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps(result, ensure_ascii=False))
raise SystemExit(0 if result['passed'] else 1)

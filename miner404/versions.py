from .pipeline import Draft, StagePlan, Step

METAL = ' In this step, work on metal only. Compare each metal part in the renders with the same part in the photo and set its metalness, roughness and base color to what the photo shows (polished, brushed or plated, and its tint); painted or coated metal stays paint. Leave every other part and every color as it is. Keep the shape, proportions, pose, parts and details as they are.'
COLOR = ' In this step, work on color only. Compare each part in the renders with the same part in the photo: where its color or its finish (matte, satin or gloss) differs from the photo, set it to what the photo shows. Leave parts that already match and keep every hue. Keep the shape, proportions, pose, parts and details as they are.'

ACTIVE_PLAN = StagePlan(
    drafts=(
        Draft(start='plain', model='gpt-6.1-sol', effort='xhigh'),
        Draft(start='proportions', model='gpt-6.1-sol', effort='xhigh'),
        Draft(start='plain', model='gpt-6.1-sol', effort='xhigh'),
        Draft(start='proportions', model='gpt-6.1-sol', effort='xhigh'),
        Draft(start='plain', model='gpt-6.1-sol', effort='xhigh'),
        Draft(start='proportions', model='gpt-6.1-sol', effort='xhigh'),
    ),
    steps=(
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), focus=('materials', 'shape'), fallback=('gpt-6.1-sol', 'high'), info=('gate',)),
        Step(rewrites=(('gpt-6-astra', 'high'),), focus=('materials', 'shape'), fallback=('gpt-6.1-sol', 'xhigh'), info=('gate',)),
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), info=('gate',)),
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), info=('gate',)),
        Step(rewrites=(('gpt-6-astra', 'high'),), fallback=('gpt-6.1-sol', 'xhigh'), info=('gate',)),
        Step(rewrites=(('gpt-6.1-sol', 'max'),), fallback=('gpt-6.1-sol', 'xhigh'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6-astra', 'high'),), fallback=('gpt-6.1-sol', 'xhigh'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(focus=('invented',), rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), info=('gate',)),
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), patch=True, info=('gate',), nudge=METAL),
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), patch=True, info=('gate',), nudge=COLOR),
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), patch=True, info=('gate',), nudge=COLOR),
    ),
    draft_keep=1,
    fill=0.999,
    render_cap=76,
    keep_dark=True,
)

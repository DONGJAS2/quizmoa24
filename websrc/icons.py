# Shared 24 px gestures, independent 64 px editorial miniatures.
gestures=dict(
 search='<circle cx="10.5" cy="10.5" r="7"/><path d="M16 16l5 5"/>',
 bookmark='<path d="M6 3h12a1 1 0 0 1 1 1v17l-7-5-7 5V4a1 1 0 0 1 1-1Z"/>',
 arrow='<path d="M4 12h16m-6-6 6 6-6 6"/>',
 left='<path d="M20 12H4m6-6-6 6 6 6"/>',
 right='<path d="m9 6 6 6-6 6"/>',
 dice='<g transform="rotate(-12 12 12)"><rect x="3" y="3" width="18" height="18" rx="4"/><path d="M8 8h0m4 4h0m4 4h0" stroke-width="3.1"/></g>',
 spark='<path d="M12 1Q13 11 23 12 13 13 12 23 11 13 1 12 11 11 12 1Z" fill="currentColor"/>',
 check='<path d="M4 12l5 5L20 6"/>',cross='<path d="M5 5l14 14M5 19 19 5"/>',
 link='<path d="M9 15l6-6m-5-2 2-2a5 5 0 0 1 7 7l-2 2m-3 3-2 2a5 5 0 0 1-7-7l2-2"/>',
 share='<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 10.5l6.8-4m-6.8 7 6.8 4"/>',
 bulb='<path d="M9 17c0-3-4.2-4.2-4.2-8.3a7.2 7.2 0 0 1 14.4 0C19.2 13 15 14 15 17Zm1 4h4"/>',
 again='<path d="M3 5v6h6M4 10a8.4 8.4 0 1 1 2 8"/>',
 book='<path d="M3 5q4-2 9 1 5-3 9-1v14q-4-2-9 1-5-3-9-1ZM12 6v14"/>',
)
def ico(k):return f'<svg class="ico" aria-hidden="true" viewBox="0 0 24 24">{gestures[k]}</svg>'
palette={'상식':('#e0f3ff','#224d7a','#76c1fd','#ffc557'),'초성':('#efe6ff','#513782','#bc9df8','#ffd374'),'넌센스':('#fff1cb','#733f16','#ffcc42','#ff8463'),'맞춤법':('#d9f6ec','#125343','#68d4b3','#ffd168'),'추리':('#ffe6e4','#823b43','#ff9e9b','#93d0ff')}
draw={
'globe':'<circle cx="32" cy="32" r="22" fill="A"/><path d="M13 22q10 3 14-4l3-8q11 2 12 7l-4 5-7-1-2 6-6 1-2-3-5 1 1 6 9 3 5 5-5 10-3-2-4-9-8-3q-2-7 2-14Zm33 2-6 5-6-2-3 7 7 2v10l6 2q10-7 10-19Z" fill="B"/>',
'flag':'<path d="M16 52h32M22 52V10" stroke-width="4"/><path d="M22 13q6-5 14-1t16-1v24q-8 5-16 1t-14 1Z" fill="A"/><path d="m36 18 2 5 5 1-4 3 1 5-4-3-5 2 2-5-4-4 5 1Z" stroke-width="1.6" fill="B"/>',
'mountain':'<circle cx="45" cy="18" r="9" fill="B"/><path d="M5 50 25 14l9 17 7-8 17 27Z" fill="A"/><path d="m15 32 10-18 10 18-6-3-4 4-5-5Z" fill="white"/>',
'planet':'<circle cx="32" cy="32" r="19" fill="A"/><path d="M14 31C-20 61 82 27 50 27l-1-4c39-7-55 49-42 13Zm26-23v9m-4-5h8" fill="B"/><circle cx="26" cy="24" r="3" fill="white"/>',
'lab':'<path d="M23 10h18l-1 5h-2v11l15 22q2 6-4 6H15q-6 0-4-6l15-22V15h-3Z" fill="white"/><path d="M19 37q7-4 13-1t12-1l9 13q2 6-4 6H15q-6 0-4-6Z" fill="A"/><circle cx="32" cy="30" r="2" fill="B"/><circle cx="28" cy="45" r="3" fill="white"/><path d="M44 40h-6m6 6h-4"/>',
'paw':'<ellipse cx="13" cy="28" rx="6" ry="8" fill="B"/><ellipse cx="25" cy="18" rx="6" ry="9" fill="A"/><ellipse cx="40" cy="18" rx="6" ry="9" fill="A"/><ellipse cx="52" cy="28" rx="6" ry="8" fill="B"/><path d="M31 31c12 0 25 23 11 23l-11-2c-21 6-22-12 0-21Z" fill="A"/>',
'palette':'<path d="M53 25c-2-24-45-17-45 8 0 18 18 26 26 18 3-4-4-9 3-13s19 2 16-13Z" fill="A"/><circle cx="21" cy="38" r="4" fill="white"/><circle cx="22" cy="25" r="4" fill="B"/><circle cx="34" cy="19" r="4" fill="#ff947c"/><path d="m40 46 15-26c3-4 6 0 4 3L45 49Z" fill="B"/><path d="m45 49-5-3c-6 0-4 8-9 9 7 2 13 0 14-6Z" fill="white"/>',
'cup':'<path d="M19 17H8q-2 15 15 15m22-15h11q2 15-15 15" fill="none"/><path d="M16 12h32q-1 25-16 30-15-5-16-30Z" fill="B"/><path d="m32 18 2 5 6 1-4 4 1 6-5-3-5 3 1-6-4-4 6-1Z" fill="white" stroke-width="1.8"/><path d="M32 42v8M21 54v-5h22v5Z" fill="A"/>',
'food':'<path d="M8 30h48q-1 14-18 19v4H26v-4Q9 44 8 30Z" fill="A"/><path d="M13 29c-1-6 4-8 9-8 3-7 12-6 16-1 7-4 14 1 13 9Z" fill="white"/><path d="m38 25 9-16m-3 16 10-14M19 38l4 3"/>',
'fruit':'<path d="M31 24Q7 10 11 35q4 22 21 16c15 7 25-16 20-26q-6-9-21-1Z" fill="A"/><path d="M31 24Q27 11 20 11M31 19q3-13 16-10-3 11-16 10Z" fill="B"/><path d="M18 35q0-6 5-6" stroke="white" stroke-width="4"/>',
'plane':'<path d="m15 42-7-1 4-5 8-1 7-8-16-8 5-5 21 4Q51 4 55 9q4 4-10 18l5 21-5 5-9-16-8 7-1 8-5 4-1-7Z" fill="A"/><path d="m9 55 5-5m-6-4-2 2m13 8-2 2" stroke-width="3"/>',
'bag':'<rect x="9" y="20" width="46" height="32" rx="6" fill="A"/><path d="M24 19v-6h16v6M9 28q23 13 46 0"/><rect x="27" y="31" width="10" height="10" rx="2" fill="B"/>',
'box':'<path d="M10 24h44v29H10Z" fill="A"/><path d="M6 21h52v9H6Zm22 0h8v32h-8ZM32 20c-2-13-21-16-16-5q2 5 16 5Zm0 0c2-13 21-16 16-5q-2 5-16 5Z" fill="B"/>',
'ball':'<circle cx="32" cy="32" r="22" fill="white"/><path d="m32 22 10 7-4 11H26l-4-11Zm0 0v-8m-6-3 6 4h0m20 14 10-3m-14 14 6 8m-18-8-6 8m2-19-10-3" fill="A"/>',
'house':'<path d="M14 30v22h36V30Z" fill="white"/><path d="m6 30 26-20 26 20-5 6-21-17-21 17Z" fill="A"/><path d="M26 52V35h12v17Z" fill="B"/>',
'cat':'<path d="M13 26 11 10l14 9q7-2 14 0l14-9-2 16c14 33-52 33-38 0Z" fill="A"/><path d="M23 32v3m18-3v3m-15 4q3 5 6 0 3 5 6 0M15 36 6 34m9 7-9 3m43-8 9-2m-9 7 9 3"/>',
'face':'<circle cx="32" cy="32" r="23" fill="A"/><path d="m17 29 5-5 5 5m10 0 5-5 5 5M20 36q12 23 24 0Z" fill="white"/><path d="M14 35h3m30 0h3" stroke="#ed7154" stroke-width="4"/>',
'ghost':'<path d="M13 30C13 4 51 4 51 30v24l-10-6-9 6-10-6-9 6Z" fill="white"/><path d="M24 28v4m16-4v4" stroke-width="5"/><ellipse cx="32" cy="39" rx="4" ry="5" fill="B"/>',
'speech':'<path d="M9 26c0-21 46-22 46 0q0 16-21 17L17 54l3-13Q9 38 9 26Z" fill="A"/><path d="M18 27h0m14 0h0m14 0h0" stroke-width="5"/>',
'bulb':'<path d="M23 42q0-6-4-9c-10-12-1-24 13-24s23 12 13 24q-4 3-4 9Z" fill="A"/><path d="M24 43h16v6H24Zm4 11h8M32 42V30m-6-4 6 5 6-5" fill="white"/><path d="m9 16-3-3m49 3 3-3M9 28H5m50 0h4"/>',
'spark':'<path d="m28 8 6 15 16 5-16 6-6 16-6-16-15-6 15-5Z" fill="A"/><path d="M48 35q1 10 11 11-10 1-11 11-1-10-11-11 10-1 11-11Zm1-27v11m-5-6h10" fill="B"/>',
'heart':'<path d="M32 52C2 34 3 16 15 13q11-3 17 7 6-10 17-7c12 3 13 21-17 39Z" fill="B"/><path d="M16 25q0-5 6-5" stroke="white" stroke-width="4"/>',
'dice':'<g transform="rotate(-15 32 32)"><rect x="12" y="12" width="40" height="40" rx="8" fill="A"/><path d="M22 22h0m20 0h0M32 32h0M22 42h0m20 0h0" stroke-width="6"/></g>',
'book':'<path d="M7 13q12-3 25 5 13-8 25-5v34q-12-3-25 5-13-8-25-5Z" fill="white"/><path d="M32 18v34m-18-28 11 3m-11 5 11 3m14-8 11-3m-11 11 11-3"/><path d="M40 14V8h9v15l-4-3-5 3Z" fill="B"/>',
'pen':'<path d="M12 39 41 10q3-3 6 0l7 7q3 3 0 6L25 52l-16 3Z" fill="A"/><path d="m12 39 13 13-16 3Zm24-24 13 13m-17-9 13 13" fill="B"/><path d="M37 51h16"/>',
'letter':'<rect x="10" y="11" width="44" height="42" rx="9" fill="A"/><path d="M20 24h13q-1 11-13 17m22-20v22m1-13h5" stroke-width="4"/>',
'note':'<rect x="14" y="10" width="36" height="45" rx="5" fill="white"/><path d="M21 17V7m11 10V7m11 10V7M22 26h19M22 34h12M22 42h8"/><path d="m34 43 6 6 14-17" fill="none" stroke="#008e71" stroke-width="5"/>',
'mail':'<rect x="8" y="15" width="48" height="34" rx="6" fill="A"/><path d="m11 19 21 15 21-15M10 45l15-14m29 14L39 31"/><circle cx="48" cy="16" r="7" fill="B"/>',
'quote':'<path d="M12 15h17v19L18 49H9l8-16h-5Zm25 0h17v19L43 49h-9l8-16h-5Z" fill="A"/>',
'ruler':'<g transform="rotate(-42 32 32)"><rect x="5" y="21" width="54" height="22" rx="3" fill="B"/><path d="M12 21v9m8-9v6m8-6v9m8-9v6m8-6v9m8-9v6"/></g>',
'tick':'<rect x="10" y="12" width="42" height="42" rx="10" fill="white"/><path d="m18 32 11 11 25-29-5-5-20 23-6-6Z" fill="A"/>',
'lens':'<path d="m38 43 13 13q4 2 6-5L44 38Z" fill="A"/><circle cx="27" cy="27" r="19" fill="B"/><circle cx="27" cy="27" r="13" fill="white"/><path d="M20 26q1-5 6-6"/>',
'key':'<path d="M9 23a15 15 0 1 1 28 8l18 18v7H44v-6h-6v-6h-5l-6-6A15 15 0 0 1 9 23Z" fill="A"/><circle cx="21" cy="20" r="5" fill="white"/>',
'lock':'<rect x="13" y="25" width="38" height="28" rx="6" fill="A"/><path d="M21 25v-5a11 11 0 0 1 22 0v5" stroke-width="4"/><circle cx="32" cy="36" r="4" fill="white"/><path d="M32 40v5"/>',
'clock':'<circle cx="32" cy="32" r="23" fill="A"/><circle cx="32" cy="32" r="18" fill="white"/><path d="M32 20v12l9 5" stroke-width="4"/>',
'compass':'<circle cx="32" cy="32" r="23" fill="white"/><path d="m19 47 8-21 19-9-8 21Z" fill="A"/><path d="m27 26 19-9-8 21Z" fill="B"/><circle cx="32" cy="32" r="3" fill="white"/>',
'chart':'<path d="M8 53V34h10v19Zm19 0V27h10v26Zm19 0V20h10v33Z" fill="A"/><path d="m10 24 12-11 10 4 12-9H34m10 0v9"/>',
'calendar':'<rect x="9" y="13" width="46" height="40" rx="7" fill="white"/><path d="M9 26v-6q0-7 7-7h32q7 0 7 7v6ZM21 9v9M43 9v9" fill="A"/><path d="M18 34h0m14 0h0m14 0h0M18 43h0m14 0h0" stroke-width="4"/>',
'gem':'<path d="M7 25 17 12h30l10 13-25 28Z" fill="B"/><path d="M7 25h50M17 12l15 41 15-41M22 25l10-13 10 13" stroke-width="2"/>'
}
groups={
    0:['globe', 'columns', 'mountain', 'planet', 'lab', 'paw', 'palette', 'cup', 'flag', 'food', 'music', 'cloud', 'leaf', 'fish', 'dino', 'pulse', 'bulb', 'gem', 'map', 'ruler'],
    1:['food', 'fruit', 'cat', 'flag', 'bag', 'box', 'ball', 'house', 'music', 'train', 'leaf', 'pen', 'fish', 'cloud', 'mountain', 'cake', 'map', 'dice', 'shirt', 'planet'],
    2:['face', 'food', 'speech', 'number', 'cycle', 'book', 'ghost', 'box', 'ruler', 'cat', 'dice', 'clock', 'people', 'lens', 'leaf', 'heart', 'key', 'pen', 'paw', 'card'],
    3:['speech', 'ruler', 'pen', 'letter', 'note', 'quote', 'tick', 'map', 'bag', 'person', 'book', 'mail', 'paw', 'people', 'card', 'bulb', 'cloud', 'house', 'lens', 'pulse'],
    4:['people', 'calendar', 'lock', 'chart', 'tick', 'lens', 'compass', 'paw', 'scale', 'train', 'cake', 'map', 'dice', 'person', 'card', 'number', 'cycle', 'cup', 'cube', 'gem'],
}
def art(category,n):
    pale,ink,main,accent=palette[category]
    group=groups[list(palette).index(category)]
    shape=draw[group[n%len(group)]].replace('"A"','"'+main+'"').replace('"B"','"'+accent+'"')
    return f'<span class="art" style="background:{pale}" aria-hidden="true"><svg viewBox="0 0 64 64" fill="none" stroke="{ink}" stroke-width="2.9" stroke-linejoin="round" stroke-linecap="round">{shape}</svg></span>'
draw.update({
'columns':'<path d="M9 26h46L32 9Zm0 23h46v5H9Z" fill="A"/><circle cx="32" cy="19" r="3" fill="B"/><path d="M14 26h6v23h-6Zm15 0h6v23h-6Zm15 0h6v23h-6Z" fill="white"/>',
'music':'<path d="M21 45V15l29-6v29h-5V20l-19 4v21Z" fill="A"/><ellipse cx="18" cy="47" rx="9" ry="7" fill="B"/><ellipse cx="42" cy="40" rx="9" ry="7" fill="B"/>',
'cloud':'<circle cx="39" cy="23" r="12" fill="B"/><path d="M39 4v3m16 16h3m-7-11 3-3M27 12l-3-3"/><path d="M17 49c-12 0-14-19-1-20 4-15 26-12 26 2 15-3 17 18 4 18Z" fill="white"/><path d="M24 38h0m11 0h0" stroke-width="4"/>',
'leaf':'<path d="M32 53V30M31 36Q8 36 8 14q25 0 23 22Zm2-7Q32 8 55 8q0 21-22 21Z" fill="A"/><path d="M16 55q16-14 32 0Z" fill="B"/>',
'fish':'<path d="M17 32 7 20v24Zm0 0Q37 4 57 32 38 60 17 32Z" fill="A"/><path d="M42 20c-7 6-7 19 0 24"/><circle cx="47" cy="30" r="1.8" fill="currentColor"/><circle cx="27" cy="13" r="4" fill="white"/>',
'dino':'<path d="M7 30c5 4 8 4 16 1Q37 27 34 17C32 4 56 5 56 21v8H44q-4 24-11 17v8h-7v-8h-6v8h-7v-9Q6 42 7 30Z" fill="A"/><circle cx="46" cy="17" r="2" fill="white"/><path d="m20 28 3-5 4 3m0-2 1-6 4 2" fill="B"/>',
'pulse':'<path d="M32 52C5 33 4 18 16 13q10-4 16 6 6-10 16-6c12 5 11 20-16 39Z" fill="A"/><path d="M6 31h16l5-7 6 16 5-9h20" stroke-width="3.5"/>',
'scale':'<path d="M32 8v44M20 53h24M13 17h38m-45 20 7-20 8 20m22 0 8-20 7 20"/><path d="M5 37h17q-8 16-17 0Zm37 0h17q-9 16-17 0Z" fill="A"/><circle cx="32" cy="17" r="5" fill="B"/>',
'train':'<rect x="13" y="9" width="38" height="39" rx="9" fill="A"/><path d="M19 17h26v13H19Z" fill="white"/><path d="M21 48l-5 7m27-7 5 7M32 17v13"/><path d="M22 39h0m20 0h0" stroke-width="5"/>',
'people':'<circle cx="21" cy="23" r="10" fill="A"/><circle cx="44" cy="23" r="9" fill="B"/><path d="M31 51q1-31 27-8v8Z" fill="B"/><path d="M5 51q3-29 33-9v9Z" fill="A"/>',
'card':'<g transform="rotate(-10,28,33)"><rect x="9" y="11" width="29" height="41" rx="4" fill="A"/></g><g transform="rotate(10,42,34)"><rect x="24" y="13" width="29" height="41" rx="4" fill="white"/><path d="m38 22 9 11-9 11-8-11Z" fill="B"/></g>',
'cycle':'<path d="M10 28q8-27 37-13l5-5 2 17-17-2 5-5q-17-9-25 8Zm44 8q-8 27-37 13l-5 5-2-17 17 2-5 5q17 9 25-8Z" fill="A"/>',
'number':'<rect x="14" y="7" width="36" height="50" rx="6" fill="A"/><path d="M21 14h22v11H21Z" fill="white"/><path d="M23 33h0m9 0h0m9 0h0m-18 8h0m9 0h0m9 0v8m-18 0h9" stroke-width="4"/>',
'cube':'<path d="M11 20 32 8l21 12v24L32 56 11 44Z" fill="A"/><path d="m11 20 21 12 21-12L32 8Z" fill="white"/><path d="M53 20 32 32v24l21-12Z" fill="B"/>',
'map':'<path d="m8 15 16-5 16 6 16-5v39l-16 5-16-6-16 5Z" fill="white"/><path d="m24 10 16 6v39l-16-6Z" fill="A"/><path d="M42 31C24 8 60 8 42 31Z" fill="B"/><path d="M14 44q10-17 19-3l7-6" stroke-dasharray="3 5"/>',
'cake':'<path d="M10 32h44v21H10Z" fill="A"/><path d="M10 31q0-5 5-5h34q5 0 5 5v5q-5 6-11 0-6 6-11 0-6 6-11 0-5 6-11 0Z" fill="white"/><path d="M32 26v-9M32 6q11 13 0 13T32 6Z" fill="B"/>',
'film':'<rect x="8" y="20" width="47" height="34" rx="4" fill="A"/><path d="M8 20h47v9H8Zm0 0-2-9 45-5 1 9Z" fill="white"/><path d="m19 20 6 9m5-9 6 9m5-9 6 9M24 9l-6 9m16-10-6 9m16-10-6 9"/><path d="M28 35v13l10-7Z" fill="B"/>',
'person':'<path d="M13 53q2-32 38 0Z" fill="B"/><circle cx="32" cy="24" r="14" fill="A"/><path d="M27 23v2m10-2v2m-8 5q3 3 6 0"/>',
'mouse':'<rect x="15" y="7" width="34" height="50" rx="17" fill="A"/><path d="M32 7v22M15 29h34"/><rect x="29" y="14" width="6" height="10" rx="3" fill="white"/>',
'drink':'<path d="M12 20h40l-6 36H18Z" fill="A"/><path d="M8 16h48v7H8Z" fill="white"/><path d="m30 15 5-7h12"/><circle cx="32" cy="38" r="8" fill="B"/>',
})
draw['shirt']='<path d="m22 10-15 8 4 13 7-3v25h28V28l7 3 4-13-15-8q-10 13-20 0Z" fill="A"/><path d="M22 10q10 8 20 0m-8 17h8v6l-4 3-4-3Z" fill="white"/>'

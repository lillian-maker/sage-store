// Icon paths copied from the installed Sage App 0.1.16 renderer (Y6 map, 24×24, stroke 1.6).
export const ICONS: Record<string, string> = {
 "search": "<path d=\"M21 21l-5-5M18 10a8 8 0 1 1-16 0 8 8 0 0 1 16 0\"/>",
 "progress": "<circle cx=\"12\" cy=\"12\" r=\"9\"/><path d=\"m10 8 6 4-6 4V8Z\"/>",
 "bell": "<path d=\"M18 8a6 6 0 0 0-12 0c0 7-3 9-3 9h18s-3-2-3-9M13.7 21a2 2 0 0 1-3.4 0\"/>",
 "check": "<path d=\"m5 12 4 4L19 6\"/>",
 "expert": "<path d=\"M14 7a4 4 0 1 1-8 0 4 4 0 0 1 8 0M3 21v-2a7 7 0 0 1 10-6.3M18 13l1.3 3.7L23 18l-3.7 1.3L18 23l-1.3-3.7L13 18l3.7-1.3z\"/>",
 "book": "<path d=\"M12 5C8 2 4 3 2 4v16c4-2 7-1 10 1 3-2 6-3 10-1V4c-3-1-6-2-10 1v16\"/>",
 "puzzle": "<path d=\"M8 3H3v6h2a2 2 0 1 1 0 4H3v8h6v-2a2 2 0 1 1 4 0v2h8v-8h-2a2 2 0 1 1 0-4h2V3h-8V2a2.5 2.5 0 1 0-5 0v1z\"/>",
 "clock": "<path d=\"M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0m-9-6v7l4 2\"/>",
 "compose": "<path d=\"M13 4H4v16h16v-9M11 13l1-4L20 1l3 3-8 8-4 1z\"/>",
 "panel": "<rect x=\"3\" y=\"4\" width=\"18\" height=\"16\" rx=\"2\"/><path d=\"M9 4v16\"/>",
 "folder": "<path d=\"M3 6h7l2 2h9v12H3ZM3 6V4h7l2 2\"/>",
 "more": "<path d=\"M4 12h.1M12 12h.1M20 12h.1\"/>",
 "down": "<path d=\"m8 10 4 4 4-4\"/>",
 "chart": "<path d=\"M3 21h18M7 21V10M12 21V4M17 21v-7\"/>",
 "logout": "<path d=\"M10 3H4v18h6m6-14 5 5-5 5M9 12h12\"/>",
 "user": "<path d=\"M16 7a4 4 0 1 1-8 0 4 4 0 0 1 8 0M4 21v-2a8 8 0 0 1 16 0v2\"/>",
 "theme": "<path d=\"M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0M12 3v18M4 8h8M3 12h9M4 16h8\"/>",
 "right": "<path d=\"m9 5 7 7-7 7\"/>",
 "refresh": "<path d=\"M20 7v5h-5M4 17v-5h5M5 8a8 8 0 0 1 13-3l2 3M4 16l2 3a8 8 0 0 0 13-3\"/>",
 "info": "<path d=\"M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0m-9-1v6m0-10v1\"/>",
 "alert": "<path d=\"M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0m-9-5v6m0 3v1\"/>",
 "settings": "<circle cx=\"12\" cy=\"12\" r=\"3\"/><path d=\"m10 2-1 3-3 1-3 1 1 4-1 4 3 2 3 1 1 4h4l1-4 3-1 3-2-1-4 1-4-3-1-3-1-1-3Z\"/>",
 "archive": "<path d=\"M3 4h18v4H3zM5 8v11a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8M10 12h4\"/>",
 "plus": "<path d=\"M12 4v16M4 12h16\"/>",
 "close": "<path d=\"m6 6 12 12M6 18 18 6\"/>",
 "grid": "<path d=\"M3 3h7v7H3zm11 0h7v7h-7zM3 14h7v7H3zm11 0h7v7h-7z\"/>"
};
export function svg(name: string, size = 18): string {
  return `<svg width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">${ICONS[name] ?? ''}</svg>`;
}
export const BRAND_ROW = "<div class=\"sg-brand-row\"><svg class=\"sage-brand-logo\" viewBox=\"0 6 384 168\" width=\"92\" height=\"40\" fill=\"none\" aria-hidden=\"true\" focusable=\"false\"><g transform=\"translate(2 10) scale(.771 .72)\"><path class=\"sage-ribbon-body\" fill=\"currentColor\" d=\"M101 27C72 32 38 49 18 72C3 89 3 108 20 121C35 133 58 141 79 147C54 157 28 164 12 176C-7 189-3 209 16 217C39 227 85 213 117 194C142 179 151 160 139 143C128 126 104 112 63 95C85 85 111 76 125 61C143 42 132 22 101 27Z\"></path><path class=\"sage-ribbon-upper\" fill=\"currentColor\" d=\"M101 27C87 29 76 33 65 39C43 52 34 69 43 82C47 88 54 92 63 95C85 85 111 76 125 61C143 42 132 22 101 27Z\"></path><path class=\"sage-ribbon-fold\" fill=\"currentColor\" d=\"M63 95C84 103 107 112 117 120C124 133 106 145 79 147C85 136 57 109 63 95Z\"></path><path class=\"sage-ribbon-lower\" fill=\"currentColor\" d=\"M79 147C105 153 120 165 112 183C104 201 76 212 45 219C33 222 23 220 16 217C-3 209-7 189 12 176C28 164 54 157 79 147Z\"></path><path class=\"sage-ribbon-star\" fill=\"currentColor\" d=\"M144 0C148 15 150 18 165 22C150 26 148 29 144 44C140 29 138 26 123 22C138 18 140 15 144 0Z\"></path></g><g class=\"sage-wordmark-path\" fill=\"currentColor\" transform=\"translate(74.555 36.661) scale(.5431 .5498)\"><path d=\"M237 52C226 39 212 34 194 34C168 34 151 47 151 67C151 86 165 95 188 101L205 106C216 109 220 112 220 120C220 128 212 133 198 133C181 133 169 126 159 116L145 132C158 147 176 154 198 154C226 154 244 141 244 120C244 100 231 91 207 85L190 80C177 77 173 74 173 68C173 60 181 55 194 55C206 55 217 60 225 69L237 52Z\"></path><path fill-rule=\"evenodd\" d=\"M329 70H350V154H329V144C321 152 311 156 298 156C273 156 255 137 255 112C255 87 273 68 298 68C311 68 322 73 329 81V70ZM329 112C329 98 318 88 303 88C288 88 278 98 278 112C278 126 288 136 303 136C318 136 329 126 329 112Z\"></path><path fill-rule=\"evenodd\" d=\"M435 70H456V151C456 181 438 199 408 199C388 199 372 191 363 177L379 163C386 173 395 179 408 179C426 179 435 170 435 153V144C427 152 417 156 405 156C380 156 362 137 362 112C362 87 380 68 405 68C418 68 428 73 435 81V70ZM435 112C435 98 424 88 409 88C394 88 385 98 385 112C385 126 394 136 409 136C424 136 435 126 435 112Z\"></path><path fill-rule=\"evenodd\" d=\"M565 117H492C494 130 504 137 519 137C531 137 540 132 548 123L564 136C553 150 538 156 518 156C490 156 470 138 470 112C470 87 490 68 516 68C544 68 565 89 565 112V117ZM492 100H543C540 89 531 84 517 84C504 84 496 90 492 100Z\"></path></g></svg></div>";

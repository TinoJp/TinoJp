import html

# Keep the ASCII artwork as individual Python strings so quote characters
# inside the artwork can never terminate the string accidentally.
ascii_art = "\\n".join([
    "",
    "",
    "",
    "",
    "                                                     ''..  ..   ^\"'",
    "                                             ..^`^``'.''..'^^\"^,Ii+-?-iI,^",
    "                          .`:,'`.           ...````````'^``\"\"^^,:Il>-}11)}?~I.",
    "                      <><iil,'               ''..`^''`\",`^\",:;;:\";ll<_?[()(()}<,",
    "                    !<<~iI^`               ..''`^^\"\"^\",;::;III!i!i!!><+_?}{)(({[_;'",
    "                   ;li<!:\".              ..'````^^\"\",:::Il!><~~~___~+>i~_?}}1{{}}_;",
    "                  \"ll!I\"^.                 .''`^,:,,:;I!ii><+]])}1){]+~~~_??][]]]]_~I,",
    "                .:;;;\"`.                   '\"\"'^\"\"::l;IIi>><+]{1}[]-+~+<<~++~+-[1{1}]?!.",
    "                `\"I;\"                   . ..'`^\",::\"I!!>li><~+~-?-_--~~~<>i>><~]1||){[?I",
    "               `,:::\"                 ..'''``\",;I::!IIi!!!!ii><<<~>><<<><>i>>>+[)///\\)?<:",
    "             ``^,,;,.                ''^\"^^\",^;:;li>!ll,Il!>>~-_+~~>>>i>!>>i>~-{\\fft/\\()!",
    "              ':;I:,'               ''`\",,::IlIl!><<i!lili>-?)((({?_<!!>!>!><~]1\\jfjjf\\1>'",
    "              ':II;,,             .'``^\",\",ll>~i>>>>l!i<~_]1fxtfrt({[+ii<i>><_?1/fjxxxt)i'",
    "              `;!i>;'          . .. ^^'`^\":I;>!li><il<-<1){|fur/fjxnzvx/1]+~--])|trrnxj1~",
    "             ':!!il!^                   .''^,\";;I!!>~+-}_+>l>:\"!l!<--][}}]>+_]}1\\/jxuvn/+.",
    "             :!>>>>\"                         ``,:;;;lII;,^'\"` ``` ``.,I!__?_l>?)/ttxvuu|_",
    "             :>>><,            '..             .^I>_<I\"\"..       .`\"l~?1{-~>><~[|nrjxcv)i",
    "             ;>><\"                              \"!{f)+!!\"'            ;>~illi>+_}fuurnv(l",
    "             i>I\"               '``.;,          ^:>)?iIl!_]<         >.   ^ .i_-](jnrxu1\"",
    "             iiI'                :zC{            :l<~iI;;>[?:;  ]!     Iv/    ;~+]|fffv}.",
    "             \"!\"                   . ''          ^;iilI::,\"I>I.     `!l:^,!<>~<i>+[(tjf_",
    "             II^                  .^:.           ';;!iil;;;!<>!;,;I!ll!~-}}-~><<~+?{/rx['`i<+<:",
    "            ^iI\"                                 `:;ll!>~<i!<--]>;,!]\\){|)??-<>i~-[1txu\\]i>??_i",
    "             I,\"`                               .`\",Il;i~~-+<_[]}[___-{(||()}?_+_{(\\ruu?_uzt+!i\"",
    "             ^^^^                '.             ``:i>!<~l,;>]/()[[}[[}1)1)\\(}}-_?(fxxuxl'!?}?iI",
    "              ^''                ^        .    ':l<|r}]<i:;\"^]j\\/|1{1}{\\/rv/)+>+?{/xnx(l\":;~1~",
    "               .                                \"I!!!ll<?[}]-)}{)(1}}{{11[[?+~~+]{|jxftf!`\"[?",
    "                                                   '         `}j??[)\\\\)1{?+<<~<+[[|frcvi  i}",
    "                                 `'              .`;</xxr{, '~f/\\|\\\\1}]?-+<i>~+-?{)\\(__1[i'",
    "                                 .\"\"`'. ..   .Ill>lI>)/((11}?_[\\tjt1?+><>>!i<+_]}1|t}!~-;",
    "                .                  ``` ..    '`::!\"',~-[][}[[}{{11|1_>i!lII!>~-]1|tf>I`",
    "                                  .           ,;,. ^!<]+-~<[[1|))1[-~>><i!ll>~-})/n?",
    "                                                  ,,,;I>}{[]]?l~I>++<~_+<i>>i~-](nf",
    "                                                     .\"`.  ,<<l`  .:!!~_~<+++_]1\\x",
    "                                 ^;            ''`      .          .^:i>i!<+_-[(t+",
    "                                  ^           \"!<_l.`\"!?-I!iI,;<iI:\"\"IlI;l~~+-{)+",
    "                                                ,,^^\";;!;I!>++_}{}+I;lI:I!!<~]}i",
    "                                                      .`:l>+-?-->~<iil;I;li~?]!",
    "                                                     `':I!i>><~~~~<<i!!lli~--l",
    "                                            .'`^'\"ll~~~<><><~~+~<~~<>!iii~+--",
    "                                            ..''\":Ii><!~____+~<!l!>~~>i>+-]]<",
    "                                               .`\";!!<<<>!i>i>>!!>~<<<<~++~_+",
    "                                                 .`\":l;:IlIl;lii<~<l;Illi<+-?!",
    "                                                           .^^::;,``\";l!><+-[l ,",
    "                                                                .`\"Ii>ii><~>:   r{",
    "                                                          ''`^,,;Il!i!!illl:'   >Q/",
    "                                                `\":;:,:\"^\":::IIIIli!Illl:^     upn",
    "                                                 ^;;:^\"^\",:;:;;;,;!!!iiiI,:`     _mdz",
    "                                                   '^\",::,,\",,\";;l!i>!lI:,,       rdddU?.",
    "           {c>                                       ^^^,,\";;:;!!l!!!I;;,^`       rbbmdOL0ZqLfl",
    "          ;JZ)                                    '`\",,,\",;;I;III;IlI;;,!^       tbbbqpdCZqZOZpdm0Cz",
    "         lfwwU\"                                  '\"\"!<><>llI;:;I!!!!l!!!        \\abkhhbbdmOOQbq0CCpC",
    "  \"~_}t\\-}c0Zp{                                 '`\",I!il!l;:;Il!!iil!>`        'OhahbkkZ0kpOwkpZZwZz",
    "_?-|t{]{[\\xOwb/                                 '`\":IllllIIIll!ii!!il          fdakhkkkJYZwZQOqpmmqZ",
    "",
    "'''",
    "",
    "lines = ascii_art.strip(\"\\n\").splitlines()",
    "",
    "# Keep character widths consistent",
    "width = max(len(line) for line in lines)",
    "lines = [line.ljust(width) for line in lines]",
    "",
    "font_size = 5",
    "line_height = 6",
    "padding = 20",
    "",
    "svg_width = width * font_size + padding * 2",
    "svg_height = len(lines) * line_height + padding * 2",
    "",
    "svg = f'''<svg xmlns=\"http://www.w3.org/2000/svg\"",
    "     width=\"{svg_width}\" height=\"{svg_height}\"",
    "     viewBox=\"0 0 {svg_width} {svg_height}\">",
    "  <rect width=\"100%\" height=\"100%\" fill=\"#161b22\"/>",
    "  <text x=\"{padding}\" y=\"{padding}\"",
    "        font-family=\"monospace\"",
    "        font-size=\"{font_size}px\"",
    "        xml:space=\"preserve\"",
    "        fill=\"#79c0ff\">",
])

lines = ascii_art.splitlines()
width = max(len(line) for line in lines)
lines = [line.ljust(width) for line in lines]

font_size = 5
line_height = 6
padding = 20
svg_width = width * font_size + padding * 2
svg_height = len(lines) * line_height + padding * 2

svg = f\'''<svg xmlns="http://www.w3.org/2000/svg"
     width="{svg_width}" height="{svg_height}"
     viewBox="0 0 {svg_width} {svg_height}">
  <rect width="100%" height="100%" fill="#161b22"/>
  <text x="{padding}" y="{padding}" font-family="monospace"
        font-size="{font_size}px" xml:space="preserve" fill="#79c0ff">
\'''

for i, line in enumerate(lines):
    safe_line = html.escape(line)
    svg += f'<tspan x="{padding}" y="{padding + (i + 1) * line_height}">{safe_line}</tspan>\\n'

svg += "</text>\\n</svg>"

with open("ascii_profile.svg", "w", encoding="utf-8") as file:
    file.write(svg)

print("ASCII profile generated successfully!")

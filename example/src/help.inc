; Help pages, in the data slice. The kit's HelpStep draws them. A page is
; seven picture rows (where each line goes), then seven lines of 24 characters.
HelpLo  .byte <HelpHello
HelpHi  .byte >HelpHello

HelpHello
        .byte 0, 16, 24, 32, 48, 56, 72
        .byte "         HELLO          "
        .byte "THE STICK MOVES A       "
        .byte "CURSOR. FIRE LEAVES A   "
        .byte "DOT. RESET CLEARS       "
        .byte "THE SMALLEST ROOM THAT  "
        .byte "USES THE WHOLE KIT      "
        .byte "FIRE TO START           "

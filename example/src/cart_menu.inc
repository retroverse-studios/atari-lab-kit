; The menu's title (24 characters) and its rooms (22 characters each).
; Six entries for two rooms, so that the menu has a second page to test.
MenuTitle .byte "    LAB KIT EXAMPLE     "
ItemLo  .byte <I0, <I1, <I2, <I3, <I4, <I5
ItemHi  .byte >I0, >I1, >I2, >I3, >I4, >I5
MenuRoom .byte ROOM_HELLO, ROOM_BARS, ROOM_HELLO, ROOM_BARS, ROOM_HELLO, ROOM_BARS
I0      .byte "HELLO                 "
I1      .byte "BARS                  "
I2      .byte "HELLO AGAIN           "
I3      .byte "BARS AGAIN            "
I4      .byte "HELLO ON PAGE TWO     "
I5      .byte "BARS ON PAGE TWO      "

; The menu's title (24 characters) and its rooms (22 characters each).
MenuTitle .byte "    LAB KIT EXAMPLE     "
ItemLo  .byte <I0, <I1
ItemHi  .byte >I0, >I1
MenuRoom .byte ROOM_HELLO, ROOM_BARS
I0      .byte "HELLO                 "
I1      .byte "BARS                  "

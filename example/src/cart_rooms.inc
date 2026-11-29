; The rooms, in room-number order: the menu is always room 0.
; Slice: the 2K slice the room's code is in.
; Init:  called once when the room is entered, with a clear picture.
; Work:  called twice a frame while the picture is off, with A = 0 the first
;        time (the controls are fresh) and 1 the second.
; Kern:  0 for the kit's 96 by 80 picture, or the room's own kernel.
RoomSlice  .byte SL_MENU, SL_HELLO, SL_BARS
RoomInitLo .byte <(MenuInit-1), <(HelloInit-1), <(BarsInit-1)
RoomInitHi .byte >(MenuInit-1), >(HelloInit-1), >(BarsInit-1)
RoomWorkLo .byte <(MenuWork-1), <(HelloWork-1), <(BarsWork-1)
RoomWorkHi .byte >(MenuWork-1), >(HelloWork-1), >(BarsWork-1)
RoomKernLo .byte 0, 0, <(BarsKernel-1)
RoomKernHi .byte 0, 0, >(BarsKernel-1)

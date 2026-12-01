; The rooms, in room-number order: the menu is always room 0.
; Slice: the 2K slice the room's code is in.
; Init:  called once when the room is entered, with a clear picture.
; Work:  called twice a frame while the picture is off, with A = 0 the first
;        time (the controls are fresh) and 1 the second.
; Kern:  0 for the kit's 96 by 80 picture, or the room's own kernel.
RoomSlice  .byte SL_MENU, SL_HELLO, SL_BARS
    IFCONST KIT_MAP
ROOM0_INIT = MapInit            ; room 0 is the map (make test-map)
ROOM0_WORK = MapWork
    ELSE
ROOM0_INIT = MenuInit
ROOM0_WORK = MenuWork
    ENDIF
RoomInitLo .byte <(ROOM0_INIT-1), <(HelloInit-1), <(BarsInit-1)
RoomInitHi .byte >(ROOM0_INIT-1), >(HelloInit-1), >(BarsInit-1)
RoomWorkLo .byte <(ROOM0_WORK-1), <(HelloWork-1), <(BarsWork-1)
RoomWorkHi .byte >(ROOM0_WORK-1), >(HelloWork-1), >(BarsWork-1)
RoomKernLo .byte 0, 0, <(BarsKernel-1)
RoomKernHi .byte 0, 0, >(BarsKernel-1)

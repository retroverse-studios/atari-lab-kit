; The lab kit's example cartridge: a menu and two rooms, as small as a
; cartridge gets. Copy this folder to start a real one. ../KIT.md explains
; every part.

        processor 6502

SLICES          = 16            ; 32K. Each slice is 2K; the last is the kit's fixed slice
SL_MENU         = 0             ; the menu, room 0
SL_SQUARES      = 1             ; the multiply's tables: the kit needs this slice
SL_DATA         = 2             ; help pages: the kit reads them from this slice
SL_HELLO        = 3
SL_BARS         = 4
MAP_PIC_SLICE   = 5             ; the map's picture, with KIT_MAP

        include "kit_defs.inc"

NITEMS          = 6             ; entries on the menu, 1 to 36, four to a page
ROOM_HELLO      = 1             ; room numbers: the order of the tables in cart_rooms.inc
ROOM_BARS       = 2
HELP_HELLO      = 0             ; help page numbers: the order in help.inc

; Each room's variables, laid over one another from ROOMZP. Only one room
; runs at a time. Each block must end by $F4, to leave the stack 12 bytes.
        org ROOMZP
    IFCONST KIT_MAP
        include "kit_map_zp.inc"        ; room 0 is the map (make test-map)
    ELSE
        include "kit_menu_zp.inc"
    ENDIF
MENUZP_END
        org ROOMZP
        include "rooms/hello_zp.inc"
HELLOZP_END
        org ROOMZP
        include "rooms/bars_zp.inc"
BARSZP_END
        IF MENUZP_END > $F4 || HELLOZP_END > $F4 || BARSZP_END > $F4
            ECHO "a room's variables leave under 12 bytes for the stack"
            ERR
        ENDIF
ZPEND   = HELLOZP_END           ; the deepest block, for the tests' stack check

        seg code

        org SL_MENU * $800
        rorg $F000
    IFCONST KIT_MAP
        include "kit_map.inc"           ; the map as room 0, its tables from src/map_spec.py
    ELSE
        include "kit_menu.inc"
    ENDIF
    IFCONST ROOMTAB_SLICE
        include "cart_rooms.inc"        ; the table of rooms here, out of the fixed slice (make test-roomtab)
    ENDIF

    IFNCONST KIT_NO_MULTIPLY
        org SL_SQUARES * $800
        rorg $F000
        include "squares.inc"   ; 2K exactly: left out with KIT_NO_MULTIPLY (make test-lean)
    ENDIF

        org SL_DATA * $800
        rorg $F000
        include "help.inc"

        org SL_HELLO * $800
        rorg $F000
        include "rooms/hello.inc"
        ECHO "slice 3, Hello:", [$F800 - *]d, "bytes free"

        org SL_BARS * $800
        rorg $F000
        include "rooms/bars.inc"
        ECHO "slice 4, Bars:", [$F800 - *]d, "bytes free"

; The empty slices, up to the fixed one: with KIT_MAP, the map's picture
; at the start of the first.
        org 5 * $800
        rorg $F000
    IFCONST KIT_MAP
        include "map_pic.inc"
    ENDIF
        ds (SLICES - 6) * $800 - (* - $F000), $FF

        include "kit_fixed.inc"

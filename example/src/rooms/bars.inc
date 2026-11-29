; Bars: a room with a kernel of its own. It draws the top 64 rows of the
; screen itself, as bands of colour, and hands back to the kit for the two
; lines of text under them.

        SUBROUTINE
BarsInit
        lda #2
        sta BDIRTY
        rts

        SUBROUTINE
BarsWork
        lda BDIRTY
        beq .out
        TIME_LEFT TEXT_TICKS
        bcc .out
        dec BDIRTY
        lda #KN_ROW
        sta trow
        lda BDIRTY
        beq .right
        lda #0
        sta tcol
        STR BSLeft, 12
        rts
.right  lda #12
        sta tcol
        STR BSRight, 12
.out    rts

; The kernel. Entered early in the blank line before the picture, with this
; slice in the window and the stack empty. It must end that line, draw 128
; lines, and jump to HiTail early in its 128th. Here: 127 lines of bars and
; one black line. No jsr and no stack: the kit parks the stack pointer on a
; TIA register for its own lines.
        SUBROUTINE
BarsKernel
        sta WSYNC               ; the end of the blank line
        ldx #0
.band   lda BarCol,x
        sta COLUBK
        ldy BarLines,x
.line   sta WSYNC
        dey
        bne .line
        inx
        cpx #8
        bne .band
        lda #0                  ; line 128: black again, and back to the kit
        sta COLUBK
        jmp HiTail

BarCol   .byte $44, $36, $28, $1A, $C8, $A6, $84, $62
BarLines .byte 16, 16, 16, 16, 16, 16, 16, 15

BSLeft  .byte "A KERNEL OF "
BSRight .byte "ITS OWN     "

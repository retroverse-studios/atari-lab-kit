; Hello: the smallest room that uses the whole kit. A help page, a cursor
; on the stick, dots, a line of text, and work cut into units that fit a frame.

H_CLEAR_TICKS   = 16            ; clearing a column takes 14 ticks of 64 cycles

; Called once when the room is entered. The picture is already clear.
        SUBROUTINE
HelloInit
        lda #0
        sta HST
        sta HDIRTY
        sta HCLR
        sta HDOTS
        lda #48
        sta HX
        lda #32
        sta HY
        rts

; Called twice a frame. A = 0 the first time: read the controls then.
; Do work only in units, and start a unit only if the timer has room for it.
        SUBROUTINE
HelloWork
        ldx HST
        bne .room
        cmp #0                  ; the help page
        bne .help
        lda btnNew
        bpl .help
        lda #1                  ; fire: into the room
        sta HST
        jmp HelloFresh
.help   lda HDIRTY              ; a help page is 14 half lines
        cmp #14
        bcs .out
        TIME_LEFT TEXT_TICKS
        bcc .out
        lda HDIRTY
        ldx #HELP_HELLO
        jsr HelpStep
        inc HDIRTY
        jmp .help
.room   cmp #0
        bne .units
        jsr HelloInput
.units  lda HCLR                ; clearing first, a column a unit
        beq .text
        TIME_LEFT H_CLEAR_TICKS
        bcc .out
        dec HCLR
        ldx HCLR
        jsr ClearCol
        jmp .units
.text   lda HDIRTY
        beq .out
        TIME_LEFT TEXT_TICKS
        bcc .out
        jsr HelloText
.out    rts

; HelloFresh: a clear picture, no dots, the cursor shown.
        SUBROUTINE
HelloFresh
        lda #12
        sta HCLR
        lda #0
        sta HDOTS
        lda #1
        sta HDIRTY
HelloCursor
        lda HX
        ldy HY
        jmp SetCursor

; The controls: joy and btn hold what is pressed, joyNew and btnNew what
; was pressed this frame and not last.
        SUBROUTINE
HelloInput
        lda btnNew
        and #$01                ; RESET
        beq .noreset
        jmp HelloFresh
.noreset
        lda btnNew
        bpl .nofire
        ldx HX                  ; fire: a dot under the cursor
        ldy HY
        jsr Plot
        sed
        clc
        lda HDOTS
        adc #1
        sta HDOTS
        cld
        lda #1
        sta HDIRTY
.nofire lda joy
        beq .done
        bpl .nr                 ; bit 7: right
        lda HX
        cmp #94
        bcs .nr
        inc HX
.nr     bit joy
        bvc .nl                 ; bit 6: left
        lda HX
        beq .nl
        dec HX
.nl     lda joy
        and #$20                ; down
        beq .nd
        lda HY
        cmp #63
        bcs .nd
        inc HY
.nd     lda joy
        and #$10                ; up
        beq .nu
        lda HY
        beq .nu
        dec HY
.nu     jmp HelloCursor
.done   rts

; The status line: "DOTS 12". Strings are drawn in pairs: even lengths, even columns.
        SUBROUTINE
HelloText
        lda #0
        sta HDIRTY
        sta tcol
        lda #ST_ROW
        sta trow
        STR HSDots, 6
        lda HDOTS
        lsr
        lsr
        lsr
        lsr
        ora #"0"
        sta HNUM
        lda HDOTS
        and #$0F
        ora #"0"
        sta HNUM+1
        lda #HNUM
        sta tptr
        lda #0
        sta tptr+1
        lda #2
        sta tlen
        jmp DrawStr

HSDots  .byte "DOTS  "

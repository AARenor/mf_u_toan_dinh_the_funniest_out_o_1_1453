# New Year out-of-office reply - make.fun entry

[![make.fun · u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e](https://make.fun/badge/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e.svg)](https://make.fun/bounty/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e)
[![rank](https://make.fun/badge/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e/AARenor/mf_u_toan_dinh_the_funniest_out_o_1_1453/rank.svg)](https://make.fun/bounty/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e/leaderboard)
[![reward](https://make.fun/badge/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e/AARenor/mf_u_toan_dinh_the_funniest_out_o_1_1453/reward.svg)](https://make.fun/bounty/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e)

Entry for the make.fun bounty u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e.
The program main.py writes one single-sentence out-of-office reply for New Year's Day
to a text file. Python 3.13, standard library only, no network access.

## Running

    MAKEFUN_OUTPUT_DIR=out python3 main.py

The output folder is taken from the MAKEFUN_OUTPUT_DIR environment variable when that
is set, otherwise from OUTPUT_DIR, otherwise /output is used. The folder is created
when missing. The program asserts the reply is between 1 and 280 characters and prints
the character count to stderr.

## What to expect

The reply is written to entry.txt inside the output folder, so the command above
produces out/entry.txt. The file is UTF-8 encoded (the sentence uses curly apostrophes,
which are multi-byte in UTF-8) and contains the sentence only, with no trailing
newline: the last byte is the final period, so the byte count is slightly higher than
the character count.

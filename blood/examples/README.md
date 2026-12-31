# Blood examples

Five small programs, written for this test and run with Blood 0.0.28 on 31 December 2026 (Ubuntu 24.04).

## These three work

| File | What it shows | What it prints |
|---|---|---|
| `price.blood` | A function with its test in the same file | `A 500 rupee shirt costs 420 rupees` |
| `rating.blood` | A type that only allows 1 to 5 | `4 out of 5 is good` |
| `greeting.blood` | `needs` says the function reads files, and the tests use a pretend file system | `Hello, friend` |

All four tests in these files passed. We also changed 420 to 421 in the price test to check that Blood notices. It did, and the test failed.

## These two are wrong on purpose

Blood refused to build both.

| File | The mistake | Blood's reason |
|---|---|---|
| `rating_refused.blood` | Uses 9 as a rating | `this value is always above 5` |
| `hidden_file_read.blood` | Reads a file without saying so | `` this call needs `std.sys.Fs` `` |

## Try one

    blood run price.blood

Tests need a Blood project around the file:

    blood new price
    cp price.blood price/main.blood
    cd price && blood test

For `greeting.blood`, put a name in a file called `name.txt` in the same folder. With `Tara` in it, the program prints `Hello, Tara`.

Blood is at a very early stage, so a later version may not accept this code.

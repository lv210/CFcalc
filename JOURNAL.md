24-25/12/2026
Started the file: testing techniques for extracting name and surname codes from full name.

25/12/26
Managed to make the surname and name rules (basically how to format the name for the code) work 👍

25/12/26
(forgot to write this down earlier) Managed to make date of birth format rules apply almost correctly, unfortunately the male/female selection doesn't function correctly

26/12/26
Almost done! Now you con insert a country or an italian town and it recovers it's code. I'll fix though, since it TECHNICALLY works, but you would have to write it without mistakes (which, if you're typing too fast, won't be possible). For now, we're only missing the control letter, the last one at the end

29/12/26
IT WORKS! The file now, after asking for data from the user, prints the correct result.  I'm only missing a close search function (because somebody might make a typo), international codes and then we should be officially done!

30/12/26
IT'S DONE! The script works almost perfectly now! I used difflib, which uses fuzzy search (iirc) and now, if you happen to make a typo (or maybe you write Stati Uniti instead of it's full name) it STILL grabs the right code. I now have to see if i'll only make it a python script or make it a website

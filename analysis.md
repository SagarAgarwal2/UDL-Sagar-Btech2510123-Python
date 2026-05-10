1. Why can't 2850 fit in one byte? What is the maximum value a single byte can
hold, and why?
2850 cannot fit in one byte because a byte has 8 bits, so it can store 2^8=256 different values. For an unsigned byte, the range is 0 to 255. 2850 is much larger than 255, so it needs more than one byte.


2. For value = 2850, show step-by-step what “value >> 8” and “value & 0xFF” give
you.
For value = 2850:
value >> 8 shifts the number right by 8 bits, which is the same as dividing by 256 and keeping the whole part. 2850 ÷ 256 = 11 remainder 34, so value >> 8 gives 11.
value & 0xFF keeps only the lowest 8 bits. That is the same as taking the remainder after dividing by 256, so it gives 34.

3. Explain what “(high << 8) | low” do during decoding. How do they reverse what
encode() did?
During decoding, (high << 8)
low puts the two pieces back together. high << 8 shifts the high part back into the upper byte, and low adds in the lower byte without overwriting those bits. It reverses encode() because encode() split the original number into upper and lower 8-bit parts, and decode() recombines them in the same positions.

4. What is the difference between a running average of the last 10 values and
the total average of all values so far? Why does it matter for live data?
A running average of the last 10 values only reflects recent behavior.
While the total average of all values so far blends in everything from the start. For live data, that matters because recent spikes or drops can get hidden in the total average, while the 10-value average reacts faster to changes.

5. Why use queue.Queue between threads instead of a plain Python list?
queue.Queue is better for threads because it is thread-safe. It handles locking for you, so one thread can add data while another removes it safely.
A list does not give you that protection, so using it between threads can cause race conditions or lost data.
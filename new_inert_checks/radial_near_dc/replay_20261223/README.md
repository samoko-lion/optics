# New near-DC arithmetic regression receipt (not historical software)

Independent static audit admitted one bounded execution of the exact proposed
4865-byte source (SHA bf919059216dfde8ed0b95dc09ecd7c5284d8b5b7233f181ecd125b06ca669c9).
Python 3.12.16, isolated -I -B, empty stdin, 5 s hard limit plus 1 s kill grace.
One run, 0.041 s, exit 0, empty stderr, 119-byte expected stdout SHA
d04b7c5d3bb4f435557c22a3818a9d97268b0af8a8b2b08bc29ac1da48280067 matched.
This verifies finite exact rational/formal coefficient arithmetic only:
cusp cancellation, aperture correction, translation and shear normalization.
It does not verify the entire order-eight local theorem, radial scan optics,
finite-dose estimation, or any historical executable identity.

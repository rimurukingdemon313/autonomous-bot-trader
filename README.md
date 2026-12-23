# signal-kick

An empty commit on this branch starts the workflows `aegis-book.yml` and `hydra-v2-book.yml` of `main`, unchanged.

The two books are written from Yahoo's daily table. The table often gets the newest session hours after GitHub's scheduled
runs. The server that runs the demo bots looks every 10 minutes and pushes here once the prices of every market are there, so
that a late session is still booked the same day. Nothing on this branch reads a price, computes a signal or writes to a book.
A session whose prices never come is not filled in by hand: the bots hold their positions, with their stops, until the next one.

# JamMan Card Tool 3.145.64

## The new texts appear in every language

The labels of the new functions — restore a backup, progress and Stop for the audio
import, the warnings and the questions — lived in a block that was no longer executed
when the program started. In every foreign language those places stayed German.

The block is now in the right place: the button reads »Ripristina copia …« in Italian,
»Restaurer la sauvegarde …« in French, »恢复备份 …« in Chinese, and so on in all eight
languages.

## So it cannot happen again

The text check now reports any statement that sits behind the start guard — those never
run at startup. The check was proven with a counter-test (it reports the fault when it is
built in).

## Not verified

- The windows were inspected in German, English, French, Italian and Chinese; Japanese,
  Portuguese and Spanish only through the text catalogs.

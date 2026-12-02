# Runnen op habrok

## Edit
Editen kan gewoon in de notebook. Als je dan iets wil runnen, moet je het converten naar python script om het op Habrok te krijgen. Die stap komt later.

## Inloggen op Habrok
[Link met volledige uitleg](https://wiki.hpc.rug.nl/habrok/connecting_to_the_system/connecting_via_vsc)

Om in te loggen op habrok doe je het volgende: \
`ctrl + Shift + P` \
typ `connect to host` \
typ `sNUMMER@interactive1.hb.hpc.rug.nl` \
kies `linux`
Vul de inloggegevens van je brightspace in

## Code krijgen
Als het de eerste keer is `git clone` om de code te krijgen, anders even `git pull`
Om de code te converteren naar .py bestaat de script `createPy.sh`. Deze installeert ook automatisch de requirements. Run hem dus op de cluster.

## Runnen
Dan om te runnen run je `sbatch jobscript.sh`.

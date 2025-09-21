# BFDI Particle Sim

A simulator for interactions between BFDI particles.

# Dependencies
This script needs pygame.

# How to use

This simulator needs a file that stores the charages in the simulation and their position.

Each line in the file should have a letter to represent the charge (r,g,b,s) and the x and y position of the particle. The three values must be separated by spaces. Check `example.txt` for examples.

Then, when you run the script, you need to include the path of the file in the command line arguments.



If the next argument is `-i`, each frame of the simulation will be saved to a directory called `images`. You then can join the files into a video using this ffmpeg command (you need to install ffmpeg first).

`ffmpeg -framerate 24 -i images\image_%05d.png -c:v libx264 -r 24 video.mp4`

Note: 24 is the framerate of the video created, this is the speed that the simulation is suposed to run at, but you can use a diffrent frame rate if you want.

Note: `-i` Significantly slows the simulation down.
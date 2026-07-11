import imageio.v3 as iio

filenames = ['toji1.png', 'toji2.png', 'toji3.png', 'toji4.png', 'toji5.png', 'toji6.png', 'toji7.png', 'toji8.png', 'toji9.png', 'toji10.png']
images = []

for filename in filenames:
    images.append(iio.imread(filename))

iio.imwrite('toji_spinning_inverted_spear_of_heaven.gif', images, duration=1, loop=0)
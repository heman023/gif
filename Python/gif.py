import imageio.v3 as iio

filenames = ['s1.png', 's2.png', 's3.png', 's4.png', 's5.png']
images = [ ]

for filename in filenames:
  images.append(iio.imread(filename))

iio.imwrite('sickflip.gif', images, duration = 500, loop = 0)
from PIL import Image, ImageChops, ImageStat


def get_diff_img(im1_file, im2_file):
    im1 = Image.open(im1_file)
    im2 = Image.open(im2_file)

    im1 = im1.convert('RGB')
    im2 = im2.convert('RGB')

    diff_img = ImageChops.difference(im1, im2)

    return diff_img, ImageStat.Stat(diff_img)


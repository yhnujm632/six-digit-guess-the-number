import requests


def edit_text_file(text):
  tf = open("data.txt", "r")
  tt = tf.read()
  tf.close()
  text_file = open("data.txt", "w")
  text_file.write(tt + text)
  text_file.close()

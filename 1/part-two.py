import argparse
from collections import Counter
import math


def main():
  parser = argparse.ArgumentParser()
  parser.add_argument("filename")
  args = parser.parse_args()

  frequencies = {}
  with open(args.filename) as f:
    for x in f:
      num = int(x)
      if num in frequencies:
        frequencies[num] += 1
      else:
        frequencies[num] = 1

  print(math.prod(list(map(lambda x: x[0], Counter(frequencies).most_common()[-3:]))))


if __name__ == "__main__":
  main()

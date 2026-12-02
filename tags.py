from collections import defaultdict

line = "siva, prakash,,,, is, a,,,,, comedian"
LOG_LINES = [
    "2026-11-29 10:01:12 INFO  user=alice action=login ok",
    "2026-11-29 10:01:15 WARN  user=bob action=upload size=12MB",
    "2026-11-29 10:02:03 ERROR user=carol action=upload failed: timeout",
    "# comment line that should be skipped",
    "",
    "2026-11-29 10:03:40 INFO  user=alice action=logout ok",
]

linetags = []
logmap = defaultdict(list)
logmaplist = []

def createtags():
   linetags = line.split(',')
   records = [r.strip() for r in linetags if r]
   print(records)

def createlogmap():
  nonEmptyOrCommentedlines = [logline for logline in LOG_LINES if logline and not logline.startswith('#')]
  for filteredlines in nonEmptyOrCommentedlines:
     entry = {}
     tokens = filteredlines.split()
     for token in tokens:                         # pick out key=value pairs
             if "=" in token:
                 key, _, value = token.partition("=")
                 logmap[key].append(value)
                 entry[key] = value
     logmaplist.append(entry)
  print(dict(logmap))
  print(logmaplist)                
 
if __name__ == "__main__":   
    createtags()
    createlogmap()
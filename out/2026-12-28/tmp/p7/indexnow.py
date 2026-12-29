  ok    the key is 32 hex characters, which is what the protocol accepts
  ok    the served file is the key and nothing else
  ok    the key file is named for the key
  ok    the payload names the host
  ok    ...and where the key can be verified
  ok    ...and carries the urls
  ok    a submission is capped at the protocol's ceiling
  ok    every url is read out of the sitemap
  ok    ...and `since` keeps only what changed on or after it
  ok    ...treating an entry with no lastmod as not known to have changed
  ok    a url the previous sitemap did not list is new, with or without a lastmod
indexnow: the previous sitemap listed 1 url(s), too few to trust; sending only what changed
indexnow: the previous sitemap listed 1 url(s), too few to trust; sending only what changed
  ok    ...but a previous sitemap too small to trust adds nothing
  ok    ...nor does one that could not be fetched
  ok    merging keeps each url once, in first-seen order
indexnow: nothing to submit
  ok    nothing is submitted for an empty list
indexnow: would submit 1 url(s) for h
  u
  ok    a dry run sends no request
  ok    the real sitemap parses to something
  ok    ...and the key file is served beside it

indexnow self-test: all passed

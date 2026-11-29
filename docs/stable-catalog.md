# v0.1.0 catalog review

The accepted RC.7 owner-device run completed 4,570 routes in 17 minutes 17 seconds, yielding 17 provider matches and four verified matches. It recorded 3,589 not found, 560 blocked, 114 timed out, 34 inconclusive, 252 errors and zero cancellations. The separate RC.6 run took about 52 minutes and produced 17 candidates. The two observations used uncontrolled live conditions. They do not measure standalone engine recall.

| Selection policy | RC.7 Deep Full | Stable Deep Full |
| --- | ---: | ---: |
| Default | 4,553 | 4,553 |
| Include adult platforms | 4,570 | 4,570 |
| Include experimental exclusions only | 4,593 | 4,593 |
| Both options | 4,613 | 4,613 |

The pinned inputs include 481 Sherlock definitions and 11,071 Maigret definitions. The compiler accepts 4,188 reviewed Maigret definitions, records 6,883 exclusions and bundles the accepted rules with their metadata. Eligible routes satisfy the active category and experimental policies. Deep combines equivalent profile routes across providers. Engine choice, category selection, mode and disabled sites then determine the requested workload. A completed check can still be blocked, time out or produce inconclusive evidence.

The 17 routes added by the adult option alone carry adult metadata. The default catalog contained no equivalent profile route for a Sherlock adult template. SpankBang has no validated public username rule in the pinned Sherlock or Maigret data. Its directory status means unsupported. The app cannot derive an account verdict from that status. An external tool’s result has unknown validation. The adult preference remains off by default.

A confirmed Mastodon account-lookup template takes precedence over the generic Forums fallback in the directory. This corrects 53 entries under default settings. Individual instances and their independent results are preserved. The category correction changes filtered workloads while leaving the Full totals above intact.

RubyGems already had an eligible profile route. Enhanced and Deep now check its first-party public profile API. A positive requires a case-insensitive match to the returned handle and a positive integer account ID. A lookup by numeric ID returning another handle stays inconclusive. The synthetic suite exercises positive, missing, wrong-identity and rate-limited responses. This HuntWick rule adds no runtime or copied third-party dataset. [RubyGems endpoint](https://github.com/rubygems/rubygems.org/blob/8d4623e862281eedeed537a606bd95e783ebf410/app/controllers/api/v1/profiles_controller.rb) · [RubyGems response fields](https://github.com/rubygems/rubygems.org/blob/8d4623e862281eedeed537a606bd95e783ebf410/app/models/user.rb) · [Pinned source comparison and limits](rc7-coverage.md)

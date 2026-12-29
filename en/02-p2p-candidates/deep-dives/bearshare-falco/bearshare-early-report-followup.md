# BearShare 2.2.2 Contemporaneous Product/Security Archive Supplement

## 2001-04-30 Security Report

[Myce "Security vulnerability in BearShare 2.2.2"](https://myce.wiki/news/Security-vulnerability-in-BearShare-2_2_2____-1707/), dated 2001-04-30, records:

- BearShare is a Windows file-sharing program by Free Peers, Inc.;
- BearShare 2.2.2 and earlier versions are affected;
- On Windows 95/98/ME, when the Web Site feature is enabled, remote attackers can download files on the local disk that are not included in the shared list;
- The report cites a 2001-04-01 version notice from BearShare news: old BearShare servents will be dropped, and users should download the latest version;
- The product download address at the time was `bearshare.com/download.htm`.

This contemporaneous report corroborates from a runtime-behavior perspective the Windows/Web Site/servent architecture and version upgrade mechanism of BearShare 2.2.2, and also places the 2001-04-16 historical record of `BEAR222.EXE` into the actual product operations timeline. However, it provides neither source code nor a PE binary, and cannot be used for personal code-style statistics on Vincent Falco.

## Authorship and Platform Boundaries

The report attributes the product only to Free Peers, Inc., without mentioning Falco's name. Authorship attribution to Falco still relies on the C++ Alliance and the 2006 legal report; the `BEAR222.EXE` binary itself has not yet been obtained. Product features/vulnerabilities can serve as evidence for the BearShare project, but the specific Web Site implementation cannot be directly attributed to Falco.

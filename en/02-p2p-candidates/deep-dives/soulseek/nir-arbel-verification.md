# Nir Arbel / Soulseek Verification

## Original Interview

Retrieved the [Slyck SoulSeek Interview Archive](https://web.archive.org/web/20170512132307/http://www.slyck.com/story356_SoulSeek_Interview). The page directly refers to Nir Arbel as SoulSeek's **lead programmer** and records his answers.

Technical details from the interview:

- Soulseek is actually more centralized than in its earlier days;
- Only search request distribution remains decentralized;
- Private messages, user info, and other system features rely on central servers;
- There are no plans to become a fully decentralized network;
- Around 1,000,000 registered usernames in 2003, with a peak of around 100,000 simultaneous online users;
- Main engineering work involves fixing server memory leaks, switching to Linux 2.6's `sys_epoll`, and optimizing the server and client;
- He explicitly rejects Freenet-style directions such as encryption, IP forwarding, and multi-source downloading;
- “SoulSeek Isle” is a test project for scaling servers.

This interview directly confirms Arbel's technical responsibilities and architectural orientation, rather than inferring his developer status solely from community nicknames.

## Code and Platform

Modern Soulseek documentation lists the client as C++/Qt and Windows/macOS/Linux, but this cannot automatically represent Arbel's personal toolchain in 2001–2003. The original Soulseek client/server source code remains unobtainable; obtainable third-party clients such as Nicotine, Museek, and slskd cannot be attributed to Arbel.

The interview explicitly mentions Linux 2.6 `sys_epoll`, server memory leaks, and server/client tuning, indicating that his actual work was centered on Unix/Linux servers; this differs noticeably from Bitcoin v0.1's Windows desktop wxWidgets client orientation.

## Profile Comparison

- P2P: Strong, Soulseek lead programmer;
- Era: From 2001 onward;
- Birth year/location/time zone: Still not reliably verified;
- Language: Modern sources state C++/Qt, but his personal language at the time is not independently confirmed;
- Platform: Interview clearly leans toward Linux server;
- Architecture: Centralized server + distributed search, not pure P2P;
- Low profile: Closely connected to the technical community, but personal background has low public exposure;
- Writing: Direct interview exists, style tends to be brief, explicit, and engineering-realist; however, cannot be statistically matched with Satoshi;
- Source code: Missing.

## Conclusion

Nir Arbel is the real Soulseek lead programmer, with experience in server scaling, memory leaks, epoll, search distribution, and large-scale user management. His P2P experience is strong, but the architecture, Linux server focus, and lack of source code make him inconsistent with the current Windows/wxWidgets personal code profile.

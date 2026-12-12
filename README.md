# Server Status

---

### Installation

1. Clone and enter the repository \
    `git clone https://github.com/philh-myftp-biz/Status`
    `cd Status`
<br>

2. Run the install command \
    `.\run.bat install`
<br>

---
### Configuration

1. Find your hostname without any dashes \
    `$hostname = ($env:COMPUTERNAME -replace '-', '')`
<br>

2. Open the *Items* folder \
    `cd Items`
<br>

3. Copy the *PC1* configuration folder \
    `Copy-Item PC1 $hostname\ -Force -Recurse`
<br>

4. Open the copied folder in your chosen browser \
    `code $hostname` \
    `explorer $hostname`
<br>

5. Modify the configuration files \
    *(You can safely delete any files that contain empty lists)*

---
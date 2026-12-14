# 首次上传到 GitHub

在 GitHub 的 `usst-micslab` 下创建空仓库，仓库名为 `Steganography-With-Constructing-Neural-Networks`。创建页上的 README、.gitignore 和 License 选项留空，本地已有项目文件。

打开 Windows 命令提示符或 Anaconda Prompt，逐行执行。前三步进入本项目、建立 main 分支并配置此仓库的提交署名。

```bat
cd /d "C:\sys_github\Steganography-With-Constructing-Neural-Networks"
git init -b main
git config --local user.name "usst-micslab"
git config --local user.email "usst-micslab@163.com"
git add .
git --no-pager diff --cached --stat
```

核对暂存清单后提交并上传。若仓库名称不同，将下面的 URL 替换为 GitHub 页面显示的 HTTPS 地址。

```bat
git commit -m "Release neural network construction steganography code"
git remote add origin https://github.com/usst-micslab/Steganography-With-Constructing-Neural-Networks.git
git push -u origin main
```

如果已经设置过 `origin`，执行 `git remote -v` 查看地址。需要更正时使用 `git remote set-url origin 仓库URL`。若当前网络需要本机代理且端口为 7897，可用 `git -c http.proxy=http://127.0.0.1:7897 push -u origin main`。

上传后运行以下两条命令。本地和远端输出的提交哈希一致，即可在 GitHub 的 main 分支看到这一版代码。

```bat
git rev-parse HEAD
git ls-remote origin refs/heads/main
```

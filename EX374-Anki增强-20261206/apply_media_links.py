# -*- coding: utf-8 -*-
"""EX374 Anki 增强：网页截图进卡片 + 来源行转 Obsidian 超链接。幂等，可重跑。"""
import json
import re
import shutil
import urllib.parse
import urllib.request
from pathlib import Path

AC = "http://127.0.0.1:8765"
VAULT = "374"
VAULT_ROOT = Path(r"D:\C_Moved\Users\83773\Standard\Downloads\Compressed\闲鱼在售-个人RHCA笔记-20261007\374")
MEDIA = Path(r"C:\Users\83773\AppData\Roaming\Anki2\837731400@qq.com\collection.media")
R2 = VAULT_ROOT / "EX374-第二轮重做-20261206" / "screenshots"
R3 = VAULT_ROOT / "EX374-解法复跑-20261206" / "screenshots"

opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def ac(action, **params):
    req = urllib.request.Request(
        AC,
        data=json.dumps({"action": action, "version": 6, "params": params}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with opener.open(req, timeout=60) as r:
        out = json.loads(r.read().decode("utf-8"))
    if out.get("error"):
        raise RuntimeError(f"{action}: {out['error']}")
    return out["result"]


# noteId -> [(media_name, desc, source_path)]
SHOTS = {
    1796542357472: [  # 题07 Hub 下载
        ("ex374-t07-certified.png", "Hub Certified 内容集", R2 / "07-hub-download/04-red-hat-certified.png"),
        ("ex374-t07-download.png", "rhel_system_roles 下载页", R2 / "07-hub-download/05-rhel-system-roles-download.png"),
    ],
    1796542437562: [  # 题08 上传/Approval
        ("ex374-t08-namespace.png", "Namespace 创建完成", R2 / "08-hub-collection/04-namespace-created.png"),
        ("ex374-t08-upload.png", "上传 Collection 对话框", R2 / "08-hub-collection/06-upload-dialog.png"),
        ("ex374-t08-import.png", "导入完成", R2 / "08-hub-collection/10-import-completed.png"),
        ("ex374-t08-approval.png", "Approval 通过", R2 / "08-hub-collection/13-approval-completed.png"),
    ],
    1796542695964: [  # 题13 Hub token / Galaxy 配置
        ("ex374-t13-token-page.png", "API token 管理页（Load token）", R2 / "13-hub-token/01-token-management.png"),
        ("ex374-t13-repo.png", "Repository Management", R2 / "13-hub-token/03-repository-management.png"),
        ("ex374-t13-cli.png", "已发布 Collection 的 CLI 配置", R2 / "13-hub-token/04-published-cli-configuration.png"),
    ],
    1796541671565: [  # 题14 Git 凭据
        ("ex374-t14-cred-type.png", "选择 Source Control 类型", R2 / "14-controller-projects/04-credential-type-selected.png"),
        ("ex374-t14-git-cred.png", "Git 凭据填写（密码掩码）", R2 / "14-controller-projects/05-git-credential-filled.png"),
    ],
    1796541675917: [  # 题14 copy file project
        ("ex374-t14-copy-project.png", "copy file project 表单", R2 / "14-controller-projects/07-copy-project-filled.png"),
        ("ex374-t14-projects-list.png", "两个项目 Sync 成功（复跑）", R3 / "14-projects.png"),
    ],
    1796541685845: [  # 题14 user project
        ("ex374-t14-user-project.png", "user project 表单", R2 / "14-controller-projects/09-user-project-filled.png"),
    ],
    1796541691556: [  # 题14 判据
        ("ex374-t14-successful.png", "项目列表均为 Successful", R2 / "14-controller-projects/11-projects-successful.png"),
    ],
    1796541696298: [  # 题15 静态清单创建
        ("ex374-t15-inv-filled.png", "静态清单表单", R2 / "15-controller-inventories/01-static-inventory-filled.png"),
        ("ex374-t15-groups-complete.png", "组结构完成", R2 / "15-controller-inventories/26-static-groups-complete.png"),
        ("ex374-t15-hosts-complete.png", "主机归属完成", R2 / "15-controller-inventories/27-static-hosts-complete.png"),
    ],
    1796541709539: [  # 题15 组与主机对应
        ("ex374-t15-servera-group.png", "servera 关联组", R2 / "15-controller-inventories/25-servera-group-associated.png"),
        ("ex374-t15-serverb-group.png", "serverb 关联组", R2 / "15-controller-inventories/20-serverb-group-associated.png"),
    ],
    1796541714478: [  # 题15 custom source 字段
        ("ex374-t15-source-filled.png", "动态源表单", R2 / "15-controller-inventories/30-dynamic-source-filled.png"),
        ("ex374-t15-source-detail.png", "动态源详情（复跑核验）", R3 / "15-dynamic-source.png"),
    ],
    1796541719033: [  # 题15 Hosts 页失败替代路径
        ("ex374-t15-load-error.png", "组内 Hosts 加载失败", R2 / "15-controller-inventories/10-development-hosts-load-error.png"),
        ("ex374-t15-global-add.png", "全局 Hosts 添加入口", R2 / "15-controller-inventories/15-global-host-add.png"),
    ],
    1796541724943: [  # 题16 创建 EE
        ("ex374-t16-ee-filled.png", "EE 表单", R2 / "16-controller-ee/01-custom-ee-filled.png"),
        ("ex374-t16-ee-saved.png", "EE 保存后详情", R2 / "16-controller-ee/02-custom-ee-saved.png"),
    ],
    1796541733698: [  # 题16 Image 字段
        ("ex374-t16-ee-detail.png", "EE 详情（复跑核验）", R3 / "16-execution-environment.png"),
    ],
    1796541803953: [  # 题17 host credential
        ("ex374-t17-host-cred.png", "Machine 凭据（密码掩码）", R2 / "17-controller-templates/02-host-credential-filled.png"),
    ],
    1796541808549: [  # 题17 静态模板
        ("ex374-t17-static-filled.png", "静态模板表单", R2 / "17-controller-templates/07-static-template-filled.png"),
        ("ex374-t17-static-job.png", "静态模板 Job Successful", R2 / "17-controller-templates/09-static-job-successful.png"),
    ],
    1796541813401: [  # 题17 动态模板
        ("ex374-t17-dynamic-filled.png", "动态模板表单", R2 / "17-controller-templates/10-dynamic-template-filled.png"),
        ("ex374-t17-dynamic-job.png", "动态模板 Job Successful", R2 / "17-controller-templates/12-dynamic-job-successful.png"),
    ],
    1796541822056: [  # 题17 用户模板
        ("ex374-t17-user-filled.png", "用户模板表单", R2 / "17-controller-templates/13-user-template-filled.png"),
        ("ex374-t17-user-job.png", "用户模板 Job Successful", R2 / "17-controller-templates/15-user-job-successful.png"),
    ],
    1796541829481: [  # 题17 Variables 编辑器
        ("ex374-t17-three.png", "三个模板齐备", R2 / "17-controller-templates/16-three-templates-complete.png"),
    ],
}

SRC_RE = re.compile(r"来源：`([^`\n]+?)(?:\.md)?`")


def obsidian_link(path_no_ext):
    return f"obsidian://open?vault={urllib.parse.quote(VAULT)}&file={urllib.parse.quote(path_no_ext)}"


def transform_extra(extra, note_id):
    changed = False

    def repl(m):
        nonlocal changed
        path = m.group(1)
        changed = True
        return f"来源：[`{path}`]({obsidian_link(path)})"

    new = extra
    if "obsidian://" not in new:
        new2 = SRC_RE.sub(repl, new)
        if new2 != new:
            new, changed = new2, True

    shots = SHOTS.get(note_id)
    if shots and "网页实跑截图" not in new:
        block = "\n\n**网页实跑截图：**\n\n" + "\n\n".join(f"![{desc}]({name})" for name, desc, _ in shots)
        new += block
        changed = True
    return new, changed


def main():
    # 1. 复制媒体
    copied = skipped = 0
    for shots in SHOTS.values():
        for name, _, src in shots:
            dst = MEDIA / name
            if dst.exists() and dst.stat().st_size == src.stat().st_size:
                skipped += 1
                continue
            if not src.exists():
                raise FileNotFoundError(src)
            shutil.copy2(src, dst)
            copied += 1
    print(f"media: copied={copied} skipped={skipped}")

    # 2. 更新卡片
    notes = json.loads(Path("notes_dump.json").read_text(encoding="utf-8"))
    updated = unchanged = 0
    for n in notes:
        new_extra, changed = transform_extra(n["extra"], n["id"])
        if not changed:
            unchanged += 1
            continue
        ac("updateNoteFields", note={"id": n["id"], "fields": {"Extra": new_extra}})
        updated += 1
        print(f"updated {n['id']} ({n['front'][:30]})")
    print(f"notes: updated={updated} unchanged={unchanged}")


if __name__ == "__main__":
    main()

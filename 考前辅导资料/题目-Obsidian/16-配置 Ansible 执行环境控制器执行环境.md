# 16. 配置 Ansible 执行环境控制器执行环境

> - [ ] 在 Ansible automation controller 中使用 `hub.lab.example.com/ee-user-supported:2.2` 执行镜像
> - [ ] 创建一个名为 `DO374 custom user execution environment` 的执行环境如果在运行前镜像不存在，请先下载

<details>
<summary>标准答案</summary>

🖥️ **[kiosk@foundation]**

`🦊firefox` 🌐 [https://controller.lab.example.com](https://controller.lab.example.com)

`Administration` / `Execution Environments` / `Add`

Name: `DO374 custom user execution environment`
Image: `hub.lab.example.com/ee-user-supported:2.2`
Pull: `Only pull the image if not present`
Organization: `Default`
Registry credential: `Default Execution Environment Registry credential`
`Save`

![自定义 EE 填表](attachments/16-controller-ee/01-custom-ee-filled.png)
![自定义 EE 保存及字段核验](attachments/16-controller-ee/02-custom-ee-saved.png)


</details>

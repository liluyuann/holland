# 霍兰德职业兴趣评测系统需求分析文档

## 1. 引言

### 1.1 项目背景
霍兰德职业兴趣理论（Holland's Theory of Career Choice）由美国心理学家约翰·霍兰德（John Holland）提出，该理论将人格类型和职业环境分为六种类型：现实型（Realistic）、研究型（Investigative）、艺术型（Artistic）、社会型（Social）、企业型（Enterprising）、常规型（Conventional），简称RIASEC模型。

本系统旨在实现一套完整的霍兰德职业兴趣测评工具，帮助用户了解自己的职业兴趣类型，并提供相应的职业建议和发展方向。

### 1.2 项目目标
开发一个基于Web的霍兰德职业兴趣评测系统，通过科学的测评问卷帮助用户识别其职业兴趣类型，并根据测评结果为用户提供个性化的职业发展建议。

## 2. 技术架构

### 2.1 技术选型
- 操作系统：Windows 10
- 数据库：SQLite
- 后端框架：Python Django
- 前端技术：Django模板系统
- 开发语言：Python、HTML、CSS、JavaScript

### 2.2 系统架构图
```
┌─────────────────┐    ┌──────────────────┐    ┌──────────────────┐
│   用户浏览器     │◄──►│   Django服务器    │◄──►│   SQLite数据库    │
└─────────────────┘    └──────────────────┘    └──────────────────┘
```

## 3. 功能需求

### 3.1 用户管理模块
- 用户注册与登录功能
- 用户信息管理（用户名、邮箱等基本信息）
- 测评历史记录查看

### 3.2 测评问卷模块
- 显示霍兰德职业兴趣测试题目
- 支持用户答题操作
- 实时计算各维度得分
- 提交答卷并生成报告

### 3.3 测评题库管理模块
- 管理测评题目（增删改查）
- 题目分类管理（对应RIASEC六个维度）
- 题目权重设置

### 3.6 权限管理模块
- 用户角色管理（普通用户、管理员等）
- 权限分配（不同角色具有不同的系统访问权限）
- 管理员后台功能访问控制
- 用户账户状态管理（启用/禁用账户）

### 3.4 测评结果分析模块
- 根据用户答题情况计算六个维度的得分
- 生成雷达图或柱状图展示用户兴趣分布
- 提供个性化的职业建议
- 推荐适合的职业类型和专业方向

### 3.5 报告展示模块
- 展示用户的测评结果
- 可视化展示各维度得分
- 提供详细的职业发展建议
- 允许用户下载或分享测评报告

## 4. 非功能需求

### 4.1 性能需求
- 页面响应时间不超过3秒
- 支持至少100个并发用户访问
- 测评结果实时生成

### 4.2 安全需求
- 用户密码加密存储
- 防止SQL注入攻击
- 防止跨站脚本攻击(XSS)
- 防止跨站请求伪造(CSRF)

### 4.3 可用性需求
- 界面简洁明了，易于操作
- 适配不同屏幕尺寸（PC、平板、手机）
- 提供清晰的操作指引

### 4.4 可维护性需求
- 代码结构清晰，注释完整
- 模块解耦，便于后续功能扩展
- 提供详细的系统文档

## 5. 数据库设计

### 5.1 用户表 (users)
| 字段名 | 类型 | 约束 | 描述 |
|--------|------|------|------|
| id | Integer | Primary Key, Auto Increment | 用户唯一标识 |
| username | Varchar(150) | Not Null, Unique | 用户名 |
| email | Varchar(254) | Not Null, Unique | 邮箱地址 |
| password | Varchar(128) | Not Null | 加密后的密码 |
| first_name | Varchar(30) | Not Null, Default '' | 名字 |
| last_name | Varchar(150) | Not Null, Default '' | 姓氏 |
| is_active | Boolean | Not Null, Default True | 账户是否激活 |
| is_staff | Boolean | Not Null, Default False | 是否为管理员 |
| date_joined | DateTime | Not Null | 账户创建时间 |
| last_login | DateTime | Nullable | 最后登录时间 |

### 5.2 题目表 (questions)
| 字段名 | 类型 | 约束 | 描述 |
|--------|------|------|------|
| id | Integer | Primary Key, Auto Increment | 题目唯一标识 |
| content | Text | Not Null | 题目内容 |
| category | Char(1) | Not Null, Check in ('R','I','A','S','E','C') | 所属维度(R/I/A/S/E/C) |
| weight | Decimal(3,2) | Not Null, Default 1.00 | 题目权重 |
| order_num | Integer | Not Null, Default 0 | 题目排序号 |
| is_active | Boolean | Not Null, Default True | 是否启用 |
| created_at | DateTime | Not Null | 创建时间 |
| updated_at | DateTime | Not Null | 更新时间 |

### 5.3 测评记录表 (assessments)
| 字段名 | 类型 | 约束 | 描述 |
|--------|------|------|------|
| id | Integer | Primary Key, Auto Increment | 测评记录唯一标识 |
| user_id | Integer | Not Null, Foreign Key to users(id) | 用户ID |
| completed_at | DateTime | Nullable | 完成时间 |
| total_score | JSON | Not Null, Default '{}' | 各维度总分 {"R": 0, "I": 0, "A": 0, "S": 0, "E": 0, "C": 0} |
| dominant_types | Varchar(10) | Not Null, Default '' | 主要类型（得分最高的1-3种类型） |
| created_at | DateTime | Not Null | 创建时间 |
| updated_at | DateTime | Not Null | 更新时间 |

### 5.4 答题记录表 (answers)
| 字段名 | 类型 | 约束 | 描述 |
|--------|------|------|------|
| id | Integer | Primary Key, Auto Increment | 答题记录唯一标识 |
| assessment_id | Integer | Not Null, Foreign Key to assessments(id) | 测评记录ID |
| question_id | Integer | Not Null, Foreign Key to questions(id) | 题目ID |
| score | Integer | Not Null, Check between 1-5 | 用户选择的分数（1-5分） |
| answered_at | DateTime | Not Null | 回答时间 |

### 5.5 角色表 (roles)
| 字段名 | 类型 | 约束 | 描述 |
|--------|------|------|------|
| id | Integer | Primary Key, Auto Increment | 角色唯一标识 |
| name | Varchar(50) | Not Null, Unique | 角色名称（如'admin', 'user'） |
| description | Text | Nullable | 角色描述 |
| created_at | DateTime | Not Null | 创建时间 |
| updated_at | DateTime | Not Null | 更新时间 |
| is_active | Boolean | Not Null, Default True | 是否启用 |

### 5.6 用户角色关联表 (user_roles)
| 字段名 | 类型 | 约束 | 描述 |
|--------|------|------|------|
| id | Integer | Primary Key, Auto Increment | 关联记录唯一标识 |
| user_id | Integer | Not Null, Foreign Key to users(id) | 用户ID |
| role_id | Integer | Not Null, Foreign Key to roles(id) | 角色ID |
| assigned_at | DateTime | Not Null | 分配时间 |
| assigned_by | Integer | Not Null, Foreign Key to users(id) | 分配人 |

### 5.7 权限表 (permissions)
| 字段名 | 类型 | 约束 | 描述 |
|--------|------|------|------|
| id | Integer | Primary Key, Auto Increment | 权限唯一标识 |
| name | Varchar(100) | Not Null, Unique | 权限名称（如'can_manage_users'） |
| codename | Varchar(100) | Not Null, Unique | 权限代码名 |
| description | Text | Nullable | 权限描述 |
| module | Varchar(50) | Not Null | 所属模块（如'user_management', 'question_bank'） |
| created_at | DateTime | Not Null | 创建时间 |

### 5.8 角色权限关联表 (role_permissions)
| 字段名 | 类型 | 约束 | 描述 |
|--------|------|------|------|
| id | Integer | Primary Key, Auto Increment | 关联记录唯一标识 |
| role_id | Integer | Not Null, Foreign Key to roles(id) | 角色ID |
| permission_id | Integer | Not Null, Foreign Key to permissions(id) | 权限ID |
| granted_at | DateTime | Not Null | 授权时间 |
| granted_by | Integer | Not Null, Foreign Key to users(id) | 授权人 |

### 5.9 职业推荐表 (careers)
| 字段名 | 类型 | 约束 | 描述 |
|--------|------|------|------|
| id | Integer | Primary Key, Auto Increment | 职业唯一标识 |
| name | Varchar(200) | Not Null | 职业名称 |
| description | Text | Not Null | 职业描述 |
| holland_types | Varchar(20) | Not Null | 适配的霍兰德类型（如"RIA", "SEC"等） |
| salary_range | Varchar(100) | Nullable | 薪资范围 |
| education_required | Text | Nullable | 所需教育背景 |
| growth_potential | Varchar(50) | Nullable | 成长潜力 |
| created_at | DateTime | Not Null | 创建时间 |
| updated_at | DateTime | Not Null | 更新时间 |
| is_active | Boolean | Not Null, Default True | 是否启用 |

### 5.10 专业推荐表 (majors)
| 字段名 | 类型 | 约束 | 描述 |
|--------|------|------|------|
| id | Integer | Primary Key, Auto Increment | 专业唯一标识 |
| name | Varchar(200) | Not Null | 专业名称 |
| description | Text | Not Null | 专业描述 |
| holland_types | Varchar(20) | Not Null | 适配的霍兰德类型（如"RIA", "SEC"等） |
| universities | Text | Nullable | 推荐院校 |
| career_prospects | Text | Nullable | 就业前景 |
| created_at | DateTime | Not Null | 创建时间 |
| updated_at | DateTime | Not Null | 更新时间 |
| is_active | Boolean | Not Null, Default True | 是否启用 |

### 5.11 表关系图
```mermaid
graph TD
    users[users] -->|user_id| assessments[assessments]
    assessments[assessments] -->|assessment_id| answers[answers]
    questions[questions] -->|question_id| answers[answers]
    careers[careers] -.->|holland_types| assessments[assessments]
    majors[majors] -.->|holland_types| assessments[assessments]
    users -->|user_id| user_roles[user_roles]
    roles -->|role_id| user_roles
    roles -->|role_id| role_permissions[role_permissions]
    permissions -->|permission_id| role_permissions
```

## 6. 界面设计

### 6.1 登录/注册页面
- 用户名输入框
- 密码输入框
- 登录/注册按钮
- 忘记密码链接

### 6.2 测评主页
- 系统介绍
- 开始测评按钮
- 历史记录查看入口

### 6.3 测评问卷页面
- 题目显示区域
- 评分选项（通常为5分制）
- 上一题/下一题导航
- 提交按钮

### 6.4 测评结果页面
- 六维得分雷达图
- 各维度解释说明
- 职业推荐列表
- 专业方向建议

## 7. 项目实施计划

### 7.1 第一阶段：基础框架搭建（1周）
- Django项目初始化
- 数据库模型设计与实现
- 用户认证系统开发

### 7.2 第二阶段：核心功能开发（2周）
- 测评问卷功能实现
- 题库管理系统开发
- 测评逻辑算法实现

### 7.3 第三阶段：结果展示与优化（1周）
- 测评报告页面开发
- 图表可视化实现
- 界面美化与优化

### 7.4 第四阶段：测试与部署（1周）
- 系统测试与Bug修复
- 性能优化
- 部署上线

## 8. 风险评估

### 8.1 技术风险
- Django框架学习成本
- 数据库性能瓶颈
- 前端兼容性问题

### 8.2 运营风险
- 题库更新维护
- 用户数据安全保护
- 系统稳定性保障

## 9. 验收标准

### 9.1 功能验收
- 用户可以完成注册、登录流程
- 用户能够正常进行测评并提交
- 系统能够正确计算并展示测评结果
- 用户可以查看历史测评记录

### 9.2 性能验收
- 页面加载时间不超过3秒
- 支持多用户并发访问
- 系统稳定运行无明显错误

### 9.3 安全验收
- 用户隐私数据得到保护
- 系统具备基本的安全防护能力
- 符合相关法律法规要求
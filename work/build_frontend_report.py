from copy import deepcopy
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.shared import Pt


SRC = Path(r"C:\Users\木言溪\Desktop\2026春《专业实训（初级）(YN3012170020)》期末大作业要求及评分表.docx")
OUT = Path(r"D:\workspace\软工实训\专业实训期末课程报告_潮验商城_已填写.docx")


def set_run_font(run, size=12, bold=False):
    run.font.name = "宋体"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
    run.font.size = Pt(size)
    run.bold = bold


def add_para(doc, text="", size=12, bold=False, align=None, first_line=True):
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    fmt = p.paragraph_format
    fmt.line_spacing = 1.5
    fmt.space_after = Pt(6)
    if first_line:
        fmt.first_line_indent = Pt(24)
    run = p.add_run(text)
    set_run_font(run, size=size, bold=bold)
    return p


def add_heading(doc, text, level=1):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10 if level == 1 else 6)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.first_line_indent = Pt(0)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if level == 1 else WD_ALIGN_PARAGRAPH.LEFT
    run = p.add_run(text)
    run.font.name = "黑体"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")
    run.font.size = Pt(16 if level == 1 else 14)
    run.bold = True
    return p


def add_bullets(doc, items):
    for item in items:
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.first_line_indent = Pt(0)
        p.paragraph_format.left_indent = Pt(24)
        run = p.add_run(f"• {item}")
        set_run_font(run, size=12)


def set_cell_border(cell):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    borders = tc_pr.first_child_found_in("w:tcBorders")
    if borders is None:
        borders = OxmlElement("w:tcBorders")
        tc_pr.append(borders)
    for edge in ("top", "left", "bottom", "right"):
        tag = f"w:{edge}"
        element = borders.find(qn(tag))
        if element is None:
            element = OxmlElement(tag)
            borders.append(element)
        element.set(qn("w:val"), "single")
        element.set(qn("w:sz"), "4")
        element.set(qn("w:space"), "0")
        element.set(qn("w:color"), "BFBFBF")


def clear_body_from_marker(doc, marker="正文标题"):
    body = doc._body._element
    children = list(body)
    marker_paragraph = next((p for p in doc.paragraphs if p.text.strip() == marker), None)
    if marker_paragraph is None:
        raise RuntimeError(f"Cannot find marker paragraph: {marker}")

    marker_idx = children.index(marker_paragraph._element)

    # Preserve final section properties if they are stored as a standalone body child.
    for child in list(body)[marker_idx:]:
        if child.tag.endswith("}sectPr"):
            continue
        body.remove(child)


def add_overview_table(doc):
    table = doc.add_table(rows=1, cols=4)
    headers = ["页面", "路由", "主要内容", "核心技术"]
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = h
        for p in cell.paragraphs:
            for r in p.runs:
                set_run_font(r, size=10.5, bold=True)

    rows = [
        ("首页推荐", "/home", "搜索栏、Banner、热门频道、今日推荐", "组件复用、Tailwind 网格布局"),
        ("分类品牌", "/category", "左侧分类、右侧专区与商品筛选", "computed 计算属性、分类过滤"),
        ("搜索页", "/search", "热门关键词与搜索建议", "v-model、表单提交、路由跳转"),
        ("搜索结果", "/search/result", "按关键词和分类展示商品", "query 参数、watch 同步 URL"),
        ("商品详情", "/product/:id", "商品图、价格、规格、查验流程", "动态路由、加入购物车"),
        ("查验保障", "/auth-service", "服务流程和平台保障说明", "卡片布局、流程可视化"),
        ("购物车", "/cart", "选中、删除、数量修改、合计", "reactive 状态、computed 总价"),
        ("订单结算", "/checkout", "地址、商品清单、提交订单", "selectedCartItems、createOrder"),
        ("我的页面", "/profile", "用户信息、统计、服务入口", "状态读取、路由入口"),
        ("订单列表", "/orders", "展示本地订单记录", "localStorage 持久化"),
    ]
    for row in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = value
            for p in cells[i].paragraphs:
                for r in p.runs:
                    set_run_font(r, size=10)
    for row in table.rows:
        for cell in row.cells:
            set_cell_border(cell)
    doc.add_paragraph()


def build_report():
    doc = Document(SRC)
    clear_body_from_marker(doc)

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.space_after = Pt(12)
    run = title.add_run("潮验商城移动端类电商前端项目报告")
    run.font.name = "黑体"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")
    run.font.size = Pt(18)
    run.bold = True

    add_heading(doc, "1. 简介")
    add_heading(doc, "1.1 目标 APP 简介", level=2)
    add_para(
        doc,
        "本次期末大作业选题为“类电商系统前端实现”，项目名称为“潮验商城”。项目定位为高仿得物风格的潮流电商移动端 H5，主要面向潮鞋、服饰、箱包、数码和户外商品的浏览、搜索、加购、结算和订单查看场景。整体界面采用手机端宽度容器，突出商品图片、价格、查验标签和底部导航，尽量贴近移动端电商 App 的使用习惯。"
    )
    add_para(
        doc,
        "项目共实现 10 个独立页面，超过课程要求的不少于 8 个页面，分别为：首页推荐、分类品牌、搜索页、搜索结果、商品详情、查验保障、购物车、订单结算、我的页面和订单列表。页面之间通过 Vue Router 管理跳转，商品、分类、购物车、订单和用户信息通过前端 mock 数据与本地状态模拟实现。"
    )

    add_heading(doc, "1.2 难点问题和相关技术简介", level=2)
    add_para(
        doc,
        "本项目需要解决的关键问题包括：移动端页面布局适配、多个页面之间的路由跳转、商品数据复用、购物车状态管理、订单本地保存、搜索过滤以及原子化 CSS 的使用。技术路线采用 Vue3 + Vite + Vue Router + Tailwind CSS + JavaScript，其中 Vue3 负责组件化开发，Vite 负责项目启动和打包，Vue Router 负责单页面应用路由，Tailwind CSS 负责原子化样式编写。"
    )
    add_bullets(
        doc,
        [
            "Vue3：使用单文件组件组织页面和复用组件，通过响应式数据驱动界面更新。",
            "Vite：作为前端构建工具，提供快速开发服务器和生产环境打包能力。",
            "Vue Router：配置 10 个页面路由，实现首页、分类、详情、购物车、结算等页面跳转。",
            "Tailwind CSS：作为原子化 CSS 工具，在页面和组件模板中直接使用 flex、grid、rounded、bg、text、gap 等工具类控制样式。",
            "localStorage：用于保存购物车和订单数据，使刷新页面后仍能保留轻量状态。",
        ],
    )

    add_heading(doc, "2. 功能页面分析说明")
    add_para(
        doc,
        "项目整体采用移动端 App 式布局，最外层使用 main.phone-shell 控制最大宽度和页面背景，每个页面主体使用 section.page 作为内容容器。常用 HTML 标记包括 main、section、nav、article、form、button、img、h1/h2/h3、p、span 和 RouterLink 等。页面布局主要使用 CSS Grid、Flex 布局和 Tailwind 原子类完成，例如 grid-cols-4、flex、items-center、justify-between、gap-2、rounded-lg、bg-white、text-sm 等。"
    )
    add_overview_table(doc)

    add_heading(doc, "2.1 首页推荐页面分析", level=2)
    add_para(
        doc,
        "首页对应 /home 路由，由 HomeView.vue 实现。页面顶部展示英文标识、项目名称和“查验服务”入口，中间使用 SearchBar 组件作为搜索入口，下面是大图 Banner、热门频道和今日推荐商品列表。热门频道使用四列网格布局展示潮鞋、服饰、箱包和数码分类，今日推荐使用 ProductCard 组件展示商品卡片。该页面主要体现了移动端商城的首屏浏览和快速入口设计。"
    )

    add_heading(doc, "2.2 分类品牌页面分析", level=2)
    add_para(
        doc,
        "分类页对应 /category 路由，由 CategoryView.vue 实现。页面左侧为分类按钮列表，右侧为当前分类专区、子分类入口和精选商品。点击左侧分类按钮会修改 activeId，activeCategory 和 filteredProducts 通过 computed 自动计算出当前分类和对应商品，实现不刷新页面的分类筛选。布局上使用 grid-cols-[82px_1fr] 构建左右结构，适合移动端窄屏展示。"
    )

    add_heading(doc, "2.3 搜索与搜索结果页面分析", level=2)
    add_para(
        doc,
        "搜索页对应 /search 路由，提供搜索框、热门关键词和搜索建议。SearchBar 组件内部使用 v-model 接收关键词，提交时跳转到 /search/result 并携带 query 参数。搜索结果页读取 URL 中的 q 和 category 参数，通过 searchProducts 函数在本地商品数据中进行过滤，并用 ProductCard 展示结果。该部分模拟了电商平台的基础搜索流程。"
    )

    add_heading(doc, "2.4 商品详情页面分析", level=2)
    add_para(
        doc,
        "商品详情页对应 /product/:id 动态路由，由 ProductDetailView.vue 实现。页面根据 route.params.id 查找商品，展示主图、品牌、名称、描述、价格、原价、想要人数、商品标签、规格选择和查验流程。底部固定操作栏包含“购物车”“加入购物车”“立即购买”三个按钮，点击加入购物车会调用 addToCart 方法，将当前商品 id、规格和数量写入购物车状态。"
    )

    add_heading(doc, "2.5 购物车、结算与订单页面分析", level=2)
    add_para(
        doc,
        "购物车页对应 /cart 路由，展示用户已加入购物车的商品，支持勾选、删除和数量加减操作，并通过 computed 自动计算合计金额。结算页对应 /checkout 路由，展示默认收货地址、已选商品清单、商品金额、运费和查验服务说明，点击提交订单后调用 createOrder 生成订单。订单页对应 /orders 路由，读取 store.orders 展示已生成的订单记录。"
    )

    add_heading(doc, "2.6 我的页面与查验保障页面分析", level=2)
    add_para(
        doc,
        "我的页面对应 /profile 路由，展示用户头像、姓名、项目说明、订单数量、购物车数量和服务菜单入口。查验保障页对应 /auth-service 路由，说明平台“先查验，再发货”的服务流程，包括卖家寄出、专业查验、包装出库和买家签收。该页面用于突出得物类潮流电商的特色服务，也能体现项目的主题辨识度。"
    )

    add_heading(doc, "3. 功能页面实现及相关技术")
    add_heading(doc, "3.1 路由实现技术", level=2)
    add_para(
        doc,
        "项目在 src/router/index.js 中使用 createRouter 和 createWebHistory 创建路由实例。routes 数组中配置了 10 个页面路径，每个路径对应一个 Vue 页面组件。例如 /home 对应 HomeView.vue，/cart 对应 CartView.vue，/product/:id 对应 ProductDetailView.vue。商品详情使用动态路由参数 id，搜索结果使用 query 参数 q 和 category，使页面能够根据 URL 展示不同内容。"
    )

    add_heading(doc, "3.2 组件化实现技术", level=2)
    add_para(
        doc,
        "项目将重复出现的界面拆分为多个组件，提高代码复用性。ProductCard 负责统一展示商品图片、品牌、名称、价格和想要人数；BottomNav 负责底部导航和购物车数量角标；PageHeader 负责顶部标题栏和返回按钮；SearchBar 负责搜索表单；SectionTitle 负责模块标题；OrderCard 负责订单展示。通过组件化拆分，页面代码更加清晰，也便于统一调整样式。"
    )

    add_heading(doc, "3.3 数据和状态管理实现技术", level=2)
    add_para(
        doc,
        "项目使用 src/data/mock.js 存放本地模拟数据，包括 Banner、分类、商品和热门搜索关键词。src/stores/shopStore.js 使用 reactive 创建全局 store，保存 cart、orders 和 address。购物车数量 cartCount 和选中商品总价 selectedTotal 使用 computed 自动计算。每次增删改购物车或提交订单后，都会调用 localStorage 保存状态，从而模拟真实电商系统中的持久化效果。"
    )

    add_heading(doc, "3.4 核心业务流程实现技术", level=2)
    add_para(
        doc,
        "浏览商品流程为：首页或分类页展示 ProductCard，点击商品卡片跳转到 /product/:id。加购流程为：详情页选择规格后调用 addToCart，将商品加入 store.cart。结算流程为：购物车页勾选商品后进入 /checkout，提交订单时 createOrder 将选中商品转换为订单对象，加入 store.orders，并从购物车中移除已结算商品。搜索流程为：SearchBar 提交关键词，搜索结果页根据关键词和分类过滤 products 数组。"
    )

    add_heading(doc, "3.5 原子化 CSS 与移动端适配", level=2)
    add_para(
        doc,
        "项目已引入 Tailwind CSS 作为原子化 CSS 工具，在 vite.config.js 中注册 @tailwindcss/vite 插件，并在 base.css 顶部使用 @import \"tailwindcss\"。页面和组件中大量使用 Tailwind 工具类，例如 flex、grid、items-center、justify-between、rounded-lg、bg-white、text-slate-500、gap-2、px-3、mt-3 等，用于快速完成布局、间距、颜色、字号和圆角设置。"
    )
    add_para(
        doc,
        "同时，项目保留少量普通 CSS 处理复杂场景，例如手机端安全区 env(safe-area-inset-bottom)、底部固定导航、图片遮罩、商品名称多行省略和 CSS 绘制图标。这样既满足原子化 CSS 的要求，又保证复杂视觉效果易于维护。"
    )

    add_heading(doc, "4. 技术总结")
    add_para(
        doc,
        "通过本次项目，我完成了一个包含 10 个页面的移动端类电商前端系统，掌握了 Vue3 单文件组件、Vue Router 路由跳转、mock 数据组织、组件复用、localStorage 本地持久化和 Tailwind 原子化 CSS 等前端开发技术。项目虽然没有真实后端接口，但通过本地数据和状态管理模拟了浏览、搜索、详情、加购、结算和订单查看等完整业务流程。"
    )
    add_para(
        doc,
        "本项目的主要收获是理解了前端工程化开发的基本流程：先进行页面规划和组件拆分，再建立路由和数据结构，最后实现具体交互和移动端样式。相比普通静态页面，本项目更加注重页面之间的数据流转和用户操作反馈，例如购物车数量角标、商品数量修改、订单生成和刷新后数据保留等。后续如果继续完善，可以增加真实后端接口、登录注册、收藏、订单详情、支付状态和更完善的响应式适配。"
    )

    add_heading(doc, "5. 源码地址")
    add_para(
        doc,
        "本地项目路径：D:\\workspace\\软工实训。"
    )
    add_para(
        doc,
        "公开源码仓库地址：待提交至 GitHub 或 Gitee 后补充。提交时需要确保仓库为公开访问，并包含 src、public、package.json、vite.config.js 等项目文件。"
    )

    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT)
    print(OUT)


if __name__ == "__main__":
    build_report()

export const banners = [
  {
    title: '潮鞋新品首发',
    subtitle: '专业查验后发货，安心入手热门款',
    image: '/images/home-banner.jpg'
  },
  {
    title: '机能外套专区',
    subtitle: '城市通勤与户外场景一站配齐',
    image: '/images/防泼水机能夹克.jpg'
  }
]

export const categories = [
  {
    id: 'sneakers',
    name: '潮鞋',
    icon: '鞋',
    children: ['篮球鞋', '跑步鞋', '板鞋', '复古鞋']
  },
  {
    id: 'fashion',
    name: '服饰',
    icon: '衣',
    children: ['夹克', '卫衣', 'T恤', '长裤']
  },
  {
    id: 'bags',
    name: '箱包',
    icon: '包',
    children: ['双肩包', '斜挎包', '托特包', '钱包']
  },
  {
    id: 'digital',
    name: '数码',
    icon: '数',
    children: ['耳机', '手表', '键盘', '相机']
  },
  {
    id: 'outdoor',
    name: '户外',
    icon: '野',
    children: ['冲锋衣', '登山鞋', '露营', '配件']
  }
]

export const products = [
  {
    id: 'p1001',
    name: 'Air Zoom Retro 银灰复古跑鞋',
    brand: 'NIKE',
    category: 'sneakers',
    price: 899,
    originPrice: 1199,
    sales: 4821,
    tags: ['平台查验', '现货速发', '热门配色'],
    image: '/images/银灰复古跑鞋.jpg',
    detailImages: [
      '/images/银灰复古跑鞋.jpg',
      '/images/银灰复古跑鞋 (2).jpg'
    ],
    description: '轻量缓震中底搭配银灰复古鞋面，适合日常通勤与街头穿搭。',
    specs: ['39', '40', '41', '42', '43']
  },
  {
    id: 'p1002',
    name: 'Shadow Court 黑白低帮板鞋',
    brand: 'VANS',
    category: 'sneakers',
    price: 529,
    originPrice: 699,
    sales: 3189,
    tags: ['经典低帮', '耐磨鞋底'],
    image: '/images/黑白低帮板鞋.jpg',
    detailImages: [
      '/images/黑白低帮板鞋.jpg',
      '/images/黑白低帮板鞋 (2).jpg'
    ],
    description: '黑白撞色低帮轮廓，适合牛仔裤、工装裤和校园日常搭配。',
    specs: ['38', '39', '40', '41', '42']
  },
  {
    id: 'p1003',
    name: 'City Shell 防泼水机能夹克',
    brand: 'ARC',
    category: 'fashion',
    price: 1280,
    originPrice: 1699,
    sales: 1570,
    tags: ['防泼水', '轻户外', '春夏新品'],
    image: '/images/防泼水机能夹克.jpg',
    detailImages: [
      '/images/防泼水机能夹克.jpg',
      '/images/防泼水机能夹克 (2).jpg'
    ],
    description: '短款机能版型，防泼水面料与多口袋设计兼顾实用和层次。',
    specs: ['S', 'M', 'L', 'XL']
  },
  {
    id: 'p1004',
    name: 'Oversize 质感重磅卫衣',
    brand: 'CHAO',
    category: 'fashion',
    price: 359,
    originPrice: 499,
    sales: 5241,
    tags: ['重磅棉', '宽松版型'],
    image: '/images/重磅宽松卫衣.jpg',
    detailImages: [
      '/images/重磅宽松卫衣.jpg',
      '/images/重磅宽松卫衣 (2).jpg'
    ],
    description: '落肩廓形和高克重面料，适合叠穿或单穿塑造休闲风格。',
    specs: ['S', 'M', 'L', 'XL']
  },
  {
    id: 'p1005',
    name: 'Urban Sling 多隔层斜挎包',
    brand: 'PORTER',
    category: 'bags',
    price: 469,
    originPrice: 599,
    sales: 2280,
    tags: ['通勤收纳', '轻量耐磨'],
    image: '/images/多隔层斜挎包.jpg',
    detailImages: [
      '/images/多隔层斜挎包.jpg',
      '/images/多隔层斜挎包 (2).jpg'
    ],
    description: '多隔层斜挎结构，手机、耳机、钥匙与卡包均可分区放置。',
    specs: ['黑色', '灰色', '军绿']
  },
  {
    id: 'p1006',
    name: 'Noise Free 真无线降噪耳机',
    brand: 'SONY',
    category: 'digital',
    price: 799,
    originPrice: 999,
    sales: 3988,
    tags: ['主动降噪', '长续航'],
    image: '/images/真无线降噪耳机.jpg',
    detailImages: [
      '/images/真无线降噪耳机.jpg',
      '/images/真无线降噪耳机 (2).jpg'
    ],
    description: '通勤、运动、学习多场景使用，支持主动降噪与通透模式。',
    specs: ['黑色', '白色', '蓝色']
  },
  {
    id: 'p1007',
    name: 'Trail Guard 轻量冲锋衣',
    brand: 'NORTH',
    category: 'outdoor',
    price: 999,
    originPrice: 1399,
    sales: 1216,
    tags: ['防风', '可收纳', '户外精选'],
    image: '/images/轻量冲锋衣.jpg',
    detailImages: [
      '/images/轻量冲锋衣.jpg',
      '/images/轻量冲锋衣 (2).jpg'
    ],
    description: '轻量防风外壳适合城市通勤、短途徒步和多变天气。',
    specs: ['M', 'L', 'XL']
  },
  {
    id: 'p1008',
    name: 'Mechanical Mini 三模机械键盘',
    brand: 'KEYLAB',
    category: 'digital',
    price: 639,
    originPrice: 799,
    sales: 860,
    tags: ['三模连接', '热插拔', '桌搭推荐'],
    image: '/images/三模机械键盘.jpg',
    detailImages: [
      '/images/三模机械键盘.jpg'
    ],
    description: '紧凑配列与三模连接，兼顾宿舍桌面空间和输入手感。',
    specs: ['青轴', '茶轴', '红轴']
  }
]

export const trendKeywords = ['银灰跑鞋', '机能夹克', '斜挎包', '降噪耳机', '重磅卫衣', '三模键盘']

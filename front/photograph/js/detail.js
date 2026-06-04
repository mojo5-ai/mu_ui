/**
 * 详情页脚本文件
 *
 * 功能：
 *   - 根据URL参数加载作品数据
 *   - 动态渲染作品详情信息
 *   - 生成场景截图画廊
 *   - 处理作品导航（上一个/下一个）
 */

/**
 * 作品数据仓库
 * 存储所有作品的信息
 */
const WORKS_DATA = {
    // 作品1：上海外滩夜景
    1: {
        id: 1,
        title: '上海外滩夜景',
        year: '2024',
        location: '上海',
        category: '都市',
        camera: 'Canon EOS R5',
        lens: 'RF 24-70mm f/2.8',
        focalLength: '35mm',
        aperture: 'f/8',
        shutterSpeed: '1/250s',
        iso: '100',
        description: `这张照片拍摄于上海外滩的黄金时刻华灯初上之时。
            我在外滩观景台上守候了整整两个小时，只为等待光线与建筑的完美结合。
            浦东的摩天大楼在暮色中亮起灯光，与对岸的历史建筑群形成鲜明对比，
            展现了上海这座国际化大都市的独特魅力。
            <br><br>
            后期处理中，我采用了低饱和度色调，突出了建筑的线条美感，
            同时保留了天空中微妙的色彩变化。这张照片也让我获得了2024年
            国家地理摄影大赛的金奖。`,
        mainImage: 'https://picsum.photos/1920/1080?random=1',
        screenshots: [
            { url: 'https://picsum.photos/800/600?random=11', caption: '外滩远景' },
            { url: 'https://picsum.photos/800/600?random=12', caption: '浦东夜景' },
            { url: 'https://picsum.photos/800/600?random=13', caption: '灯光特写' },
            { url: 'https://picsum.photos/800/600?random=14', caption: '人像结合' }
        ]
    },

    // 作品2：西湖日出
    2: {
        id: 2,
        title: '西湖日出',
        year: '2024',
        location: '杭州',
        category: '自然',
        camera: 'Sony A7R IV',
        lens: 'FE 16-35mm f/2.8',
        focalLength: '24mm',
        aperture: 'f/11',
        shutterSpeed: '1/30s',
        iso: '200',
        description: `清晨的西湖笼罩在一层薄雾之中，太阳从远处的山峦后缓缓升起，
            金色的阳光穿透晨雾，洒在湖面上，构成了一幅诗意盎然的画卷。
            <br><br>
            拍摄这张照片需要凌晨4点起床，驱车一小时到达西湖断桥边，
            找好机位后静静等待。幸运的是，那天的朝霞非常绚烂，
            整个湖面被染成了金黄色，湖边的垂柳在晨风中轻轻摇曳。
            <br><br>
            后期我重点处理了晨雾的层次感，保留了太阳光芒的温暖色调。`,
        mainImage: 'https://picsum.photos/1920/1080?random=2',
        screenshots: [
            { url: 'https://picsum.photos/800/600?random=21', caption: '断桥全景' },
            { url: 'https://picsum.photos/800/600?random=22', caption: '晨雾特写' },
            { url: 'https://picsum.photos/800/600?random=23', caption: '湖面倒影' },
            { url: 'https://picsum.photos/800/600?random=24', caption: '苏堤春晓' }
        ]
    },

    // 作品3：成都茶馆人物
    3: {
        id: 3,
        title: '成都茶馆人物',
        year: '2023',
        location: '成都',
        category: '人像',
        camera: 'Leica M10-R',
        lens: 'Summilux 35mm f/1.4',
        focalLength: '35mm',
        aperture: 'f/2',
        shutterSpeed: '1/125s',
        iso: '400',
        description: `在成都人民公园的鹤鸣茶社，我遇到了一位正在品茶的老大爷。
            他的眼神中透露出一种历经沧桑后的从容与淡定，仿佛在诉说着成都这座城市的故事。
            <br><br>
            我没有打断他的悠闲时光，而是远远地用长焦镜头捕捉下了这个瞬间。
            后期处理中，我采用了黑白色调，去除色彩的干扰，
            让人物的表情和神态更加突出。
            <br><br>
            这张照片入选了2023年平遥国际摄影大展。`,
        mainImage: 'https://picsum.photos/1920/1080?random=3',
        screenshots: [
            { url: 'https://picsum.photos/800/600?random=31', caption: '茶馆全貌' },
            { url: 'https://picsum.photos/800/600?random=32', caption: '盖碗茶' },
            { url: 'https://picsum.photos/800/600?random=33', caption: '老成都生活' },
            { url: 'https://picsum.photos/800/600?random=34', caption: '午后阳光' }
        ]
    },

    // 作品4：西安钟楼
    4: {
        id: 4,
        title: '西安钟楼',
        year: '2023',
        location: '西安',
        category: '建筑',
        camera: 'Canon EOS R5',
        lens: 'RF 15-35mm f/2.8',
        focalLength: '15mm',
        aperture: 'f/8',
        shutterSpeed: '1/60s',
        iso: '100',
        description: `西安钟楼始建于明朝洪武年间，是西安的标志性建筑之一。
            夜幕降临后，钟楼在灯光的照耀下显得格外庄严肃穆。
            <br><br>
            为了拍到这张照片，我在钟楼四周寻找了多个角度，
            最终选择了这个能够同时展现钟楼主体和周围车流的机位。
            使用长时间曝光技术，让车灯形成流动的光轨，
            为静态的建筑增添了一丝动感。
            <br><br>
            后期处理中，我对建筑进行了HDR合成，
            保留了亮部和暗部的细节。`,
        mainImage: 'https://picsum.photos/1920/1080?random=4',
        screenshots: [
            { url: 'https://picsum.photos/800/600?random=41', caption: '钟楼全景' },
            { url: 'https://picsum.photos/800/600?random=42', caption: '斗拱结构' },
            { url: 'https://picsum.photos/800/600?random=43', caption: '夜景灯光' },
            { url: 'https://picsum.photos/800/600?random=44', caption: '车流光轨' }
        ]
    },

    // 作品5：北京CBD
    5: {
        id: 5,
        title: '北京CBD',
        year: '2022',
        location: '北京',
        category: '都市',
        camera: 'Nikon Z7 II',
        lens: 'NIKKOR Z 14-24mm f/2.8',
        focalLength: '18mm',
        aperture: 'f/11',
        shutterSpeed: '1/125s',
        iso: '100',
        description: `北京CBD是中国中央电视台总部大楼所在地，
            也是北京最现代化的区域之一。这张照片拍摄于黄昏时分，
            天空中还残留着最后一抹晚霞，与城市的灯光形成冷暖对比。
            <br><br>
            我选择了中国尊大楼作为画面的主体，
            其独特的外观设计与远处的央视大楼形成有趣的呼应。
            <br><br>
            后期处理中，我强调了天空与建筑的对比，
            营造出一种未来感与科技感的氛围。`,
        mainImage: 'https://picsum.photos/1920/1080?random=5',
        screenshots: [
            { url: 'https://picsum.photos/800/600?random=51', caption: 'CBD全景' },
            { url: 'https://picsum.photos/800/600?random=52', caption: '中国尊' },
            { url: 'https://picsum.photos/800/600?random=53', caption: '央视大楼' },
            { url: 'https://picsum.photos/800/600?random=54', caption: '车流' }
        ]
    },

    // 作品6：灵隐寺秋色
    6: {
        id: 6,
        title: '灵隐寺秋色',
        year: '2022',
        location: '杭州',
        category: '自然',
        camera: 'Sony A7R IV',
        lens: 'FE 24-70mm f/2.8',
        focalLength: '50mm',
        aperture: 'f/5.6',
        shutterSpeed: '1/60s',
        iso: '400',
        description: `灵隐寺是杭州最著名的佛教寺院，深秋时节，
            寺内的枫叶红遍枝头，与古建筑相互映衬，美不胜收。
            <br><br>
            这张照片拍摄于一个雨后的清晨，
            湿润的空气中弥漫着淡淡的檀香味，阳光透过树叶的缝隙洒落下来，
            形成美丽的光斑。我选择了一个能够同时展现寺院建筑和秋叶的视角。
            <br><br>
            后期处理中，我采用了暖色调来强化秋天的氛围。`,
        mainImage: 'https://picsum.photos/1920/1080?random=6',
        screenshots: [
            { url: 'https://picsum.photos/800/600?random=61', caption: '灵隐寺山门' },
            { url: 'https://picsum.photos/800/600?random=62', caption: '枫叶特写' },
            { url: 'https://picsum.photos/800/600?random=63', caption: '飞来峰' },
            { url: 'https://picsum.photos/800/600?random=64', caption: '香火' }
        ]
    },

    // 作品7：上海老弄堂
    7: {
        id: 7,
        title: '上海老弄堂',
        year: '2021',
        location: '上海',
        category: '人像',
        camera: 'Leica M10-R',
        lens: 'Summilux 50mm f/1.4',
        focalLength: '50mm',
        aperture: 'f/1.4',
        shutterSpeed: '1/500s',
        iso: '200',
        description: `上海的弄堂是这座城市最具市井气息的地方，
            也是老上海人生活的缩影。这张照片拍摄于虹口区的
            一条百年老弄堂，阳光透过狭窄的通道洒落下来，
            形成明暗对比的光影。
            <br><br>
            一位老奶奶正坐在门口择菜，神态悠然自得。
            我被这个场景深深打动，用大光圈镜头捕捉下了这个温馨的瞬间。
            <br><br>
            后期处理中，我保持了现场光影的自然对比，
            没有做过多的调整。`,
        mainImage: 'https://picsum.photos/1920/1080?random=7',
        screenshots: [
            { url: 'https://picsum.photos/800/600?random=71', caption: '弄堂入口' },
            { url: 'https://picsum.photos/800/600?random=72', caption: '石库门' },
            { url: 'https://picsum.photos/800/600?random=73', caption: '晾晒衣物' },
            { url: 'https://picsum.photos/800/600?random=74', caption: '猫咪' }
        ]
    },

    // 作品8：大雁塔
    8: {
        id: 8,
        title: '大雁塔',
        year: '2021',
        location: '西安',
        category: '建筑',
        camera: 'Canon EOS R5',
        lens: 'RF 70-200mm f/2.8',
        focalLength: '135mm',
        aperture: 'f/8',
        shutterSpeed: '1/250s',
        iso: '100',
        description: `大雁塔是唐代长安城中的著名佛塔，
            也是现存最早、规模最大的唐代四方楼阁式砖塔。
            夜晚的大雁塔在灯光的照耀下显得神秘而庄严。
            <br><br>
            这张照片采用竖幅构图，将大雁塔置于画面中央，
            背景是深蓝色的天空。为了表现建筑的雄伟，
            我使用了长焦镜头来压缩空间。
            <br><br>
            后期处理中，我对天空进行了色彩渲染，
            增添了一丝神秘感。`,
        mainImage: 'https://picsum.photos/1920/1080?random=8',
        screenshots: [
            { url: 'https://picsum.photos/800/600?random=81', caption: '大雁塔全景' },
            { url: 'https://picsum.photos/800/600?random=82', caption: '塔檐特写' },
            { url: 'https://picsum.photos/800/600?random=83', caption: '夜景灯光' },
            { url: 'https://picsum.photos/800/600?random=84', caption: '倒影池' }
        ]
    }
};

/**
 * 作品详情页管理器
 */
class DetailPage {
    /**
     * 创建详情页管理器
     */
    constructor() {
        // 获取URL参数中的作品ID
        this.workId = this.getWorkIdFromUrl();

        // 初始化页面
        this.init();
    }

    /**
     * 从URL获取作品ID
     * @returns {number} 作品ID
     */
    getWorkIdFromUrl() {
        const urlParams = new URLSearchParams(window.location.search);
        const id = urlParams.get('id');
        return id ? parseInt(id, 10) : 1;
    }

    /**
     * 初始化详情页
     */
    init() {
        // 获取作品数据
        const work = WORKS_DATA[this.workId];

        // 如果作品存在，渲染页面
        if (work) {
            this.renderWork(work);
            this.setupNavigation();
            this.updatePageTitle(work.title);
        } else {
            // 如果作品不存在，显示错误信息
            this.showError();
        }
    }

    /**
     * 渲染作品详情
     * @param {Object} work - 作品数据对象
     */
    renderWork(work) {
        // 渲染主图
        const heroImage = document.getElementById('heroImage');
        if (heroImage) {
            heroImage.src = work.mainImage;
            heroImage.alt = work.title;
            heroImage.classList.add('loaded');
        }

        // 渲染基本信息
        document.getElementById('workTitle').textContent = work.title;
        document.getElementById('workYear').textContent = work.year;
        document.getElementById('workLocation').textContent = work.location;
        document.getElementById('workCategory').textContent = work.category;

        // 渲染拍摄参数
        document.getElementById('workCamera').textContent = work.camera;
        document.getElementById('cameraModel').textContent = work.camera;
        document.getElementById('lens').textContent = work.lens;
        document.getElementById('focalLength').textContent = work.focalLength;
        document.getElementById('aperture').textContent = work.aperture;
        document.getElementById('workAperture').textContent = work.aperture;
        document.getElementById('shutterSpeed').textContent = work.shutterSpeed;
        document.getElementById('iso').textContent = work.iso;

        // 渲染描述
        document.getElementById('workDescription').innerHTML = work.description;

        // 渲染场景截图画廊
        this.renderScreenshots(work.screenshots);
    }

    /**
     * 渲染场景截图画廊
     * @param {Array} screenshots - 截图数组
     */
    renderScreenshots(screenshots) {
        const gallery = document.getElementById('screenshotGallery');
        if (!gallery) return;

        gallery.innerHTML = '';

        screenshots.forEach((shot, index) => {
            const item = document.createElement('div');
            item.className = 'screenshot-item glass';
            item.innerHTML = `
                <img src="${shot.url}" alt="${shot.caption}" class="lazy-image">
            `;

            // 点击截图可查看大图（简单实现）
            item.addEventListener('click', () => {
                window.open(shot.url, '_blank');
            });

            gallery.appendChild(item);

            // 懒加载图片
            setTimeout(() => {
                const img = item.querySelector('img');
                img.src = shot.url;
                img.classList.add('loaded');
            }, index * 100);
        });
    }

    /**
     * 设置作品导航
     */
    setupNavigation() {
        const prevLink = document.getElementById('prevWork');
        const nextLink = document.getElementById('nextWork');

        // 计算上一个和下一个作品ID
        const prevId = this.workId > 1 ? this.workId - 1 : null;
        const nextId = this.workId < Object.keys(WORKS_DATA).length ? this.workId + 1 : null;

        // 设置导航链接
        if (prevLink) {
            if (prevId) {
                prevLink.href = `detail.html?id=${prevId}`;
                prevLink.style.opacity = '1';
            } else {
                prevLink.style.opacity = '0.3';
                prevLink.style.pointerEvents = 'none';
            }
        }

        if (nextLink) {
            if (nextId) {
                nextLink.href = `detail.html?id=${nextId}`;
                nextLink.style.opacity = '1';
            } else {
                nextLink.style.opacity = '0.3';
                nextLink.style.pointerEvents = 'none';
            }
        }
    }

    /**
     * 更新页面标题
     * @param {string} title - 作品标题
     */
    updatePageTitle(title) {
        const pageTitle = document.getElementById('pageTitle');
        if (pageTitle) {
            pageTitle.textContent = `${title} | 光影画廊`;
        }
    }

    /**
     * 显示错误信息
     */
    showError() {
        document.querySelector('.detail-content').innerHTML = `
            <div class="glass" style="padding: 3rem; text-align: center;">
                <p style="font-size: 4rem; margin-bottom: 1rem;">🔍</p>
                <h2 style="margin-bottom: 1rem;">作品不存在</h2>
                <p style="color: var(--text-secondary);">
                    抱歉，您查找的作品不存在或已被删除。
                </p>
                <a href="index.html" class="back-button" style="margin-top: 2rem; display: inline-flex;">
                    ← 返回作品集
                </a>
            </div>
        `;
    }
}

// 页面加载完成后初始化详情页
document.addEventListener('DOMContentLoaded', () => {
    // 延迟初始化，确保 DOM 已完全加载
    setTimeout(() => {
        const detailPage = new DetailPage();
    }, 100);
});

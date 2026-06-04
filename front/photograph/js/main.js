/**
 * 主脚本文件
 *
 * 功能：
 *   - 主题切换（暗色/亮色）
 *   - 作品筛选功能
 *   - 图片懒加载
 *   - 加载动画控制
 */

/**
 * 主题管理器
 * 负责切换和保存主题状态
 */
class ThemeManager {
    /**
     * 创建主题管理器
     */
    constructor() {
        // 获取主题切换按钮
        this.toggleButton = document.getElementById('themeToggle');

        // 主题状态（true = 亮色主题）
        this.isLightTheme = false;

        // 初始化
        this.init();
    }

    /**
     * 初始化主题管理器
     */
    init() {
        // 从本地存储读取保存的主题
        const savedTheme = localStorage.getItem('theme');

        // 如果有保存的主题，应用它
        if (savedTheme === 'light') {
            this.setLightTheme();
        } else {
            this.setDarkTheme();
        }

        // 绑定切换事件
        this.toggleButton.addEventListener('click', () => this.toggle());
    }

    /**
     * 切换主题
     */
    toggle() {
        if (this.isLightTheme) {
            this.setDarkTheme();
        } else {
            this.setLightTheme();
        }
    }

    /**
     * 设置为亮色主题
     */
    setLightTheme() {
        this.isLightTheme = true;
        document.documentElement.setAttribute('data-theme', 'light');
        this.toggleButton.textContent = '🌙'; // 月亮图标表示切换到暗色
        localStorage.setItem('theme', 'light');
    }

    /**
     * 设置为暗色主题
     */
    setDarkTheme() {
        this.isLightTheme = false;
        document.documentElement.removeAttribute('data-theme');
        this.toggleButton.textContent = '☀️'; // 太阳图标表示切换到亮色
        localStorage.setItem('theme', 'dark');
    }
}

/**
 * 作品筛选器
 * 负责根据筛选条件过滤作品卡片
 */
class WorkFilter {
    /**
     * 创建作品筛选器
     */
    constructor() {
        // 获取筛选器元素
        this.yearFilter = document.getElementById('filterYear');
        this.nameFilter = document.getElementById('filterName');
        this.locationFilter = document.getElementById('filterLocation');

        // 获取作品网格容器
        this.worksGrid = document.getElementById('worksGrid');

        // 获取所有作品卡片
        this.workCards = document.querySelectorAll('.work-card');

        // 初始化
        this.init();
    }

    /**
     * 初始化筛选器
     */
    init() {
        // 绑定筛选事件
        this.yearFilter.addEventListener('change', () => this.applyFilters());
        this.nameFilter.addEventListener('change', () => this.applyFilters());
        this.locationFilter.addEventListener('change', () => this.applyFilters());
    }

    /**
     * 应用筛选条件
     */
    applyFilters() {
        // 获取当前筛选条件
        const year = this.yearFilter.value;
        const name = this.nameFilter.value;
        const location = this.locationFilter.value;

        // 遍历所有作品卡片
        this.workCards.forEach(card => {
            // 获取卡片的数据属性
            const cardYear = card.getAttribute('data-year');
            const cardName = card.getAttribute('data-name');
            const cardLocation = card.getAttribute('data-location');

            // 检查是否匹配所有筛选条件
            const matchesYear = !year || year === cardYear;
            const matchesName = !name || name === cardName;
            const matchesLocation = !location || location === cardLocation;

            // 根据匹配结果显示/隐藏卡片
            if (matchesYear && matchesName && matchesLocation) {
                this.showCard(card);
            } else {
                this.hideCard(card);
            }
        });

        // 更新无结果提示
        this.updateNoResultsMessage();
    }

    /**
     * 显示卡片
     * @param {HTMLElement} card - 作品卡片元素
     */
    showCard(card) {
        card.style.display = 'block';
        // 添加淡入动画
        card.style.opacity = '0';
        setTimeout(() => {
            card.style.transition = 'opacity 0.3s ease';
            card.style.opacity = '1';
        }, 50);
    }

    /**
     * 隐藏卡片
     * @param {HTMLElement} card - 作品卡片元素
     */
    hideCard(card) {
        card.style.opacity = '0';
        setTimeout(() => {
            card.style.display = 'none';
        }, 300);
    }

    /**
     * 更新无结果提示
     */
    updateNoResultsMessage() {
        // 检查是否有可见的卡片
        const visibleCards = Array.from(this.workCards).filter(
            card => card.style.display !== 'none'
        );

        // 获取或创建无结果提示元素
        let noResultsEl = document.getElementById('noResultsMessage');

        if (visibleCards.length === 0) {
            // 如果没有可见卡片，显示提示
            if (!noResultsEl) {
                noResultsEl = document.createElement('div');
                noResultsEl.id = 'noResultsMessage';
                noResultsEl.className = 'glass';
                noResultsEl.style.cssText = `
                    text-align: center;
                    padding: 3rem;
                    margin: 2rem 0;
                    color: var(--text-secondary);
                `;
                noResultsEl.innerHTML = `
                    <p style="font-size: 3rem; margin-bottom: 1rem;">🔍</p>
                    <p>没有找到匹配的作品</p>
                    <p style="font-size: 0.9rem; margin-top: 0.5rem;">试试调整筛选条件</p>
                `;
                this.worksGrid.parentNode.insertBefore(noResultsEl, this.worksGrid);
            }
        } else {
            // 如果有可见卡片，隐藏提示
            if (noResultsEl) {
                noResultsEl.remove();
            }
        }
    }
}

/**
 * 图片懒加载管理器
 * 实现图片的延迟加载，提升页面性能
 */
class LazyLoader {
    /**
     * 创建懒加载管理器
     */
    constructor() {
        // 初始化
        this.init();
    }

    /**
     * 初始化懒加载
     */
    init() {
        // 获取所有需要懒加载的图片
        this.images = document.querySelectorAll('.lazy-image');

        // 如果有懒加载图片
        if (this.images.length > 0) {
            // 使用 Intersection Observer 监听图片可见性
            if ('IntersectionObserver' in window) {
                this.setupObserver();
            } else {
                // 如果浏览器不支持 IntersectionObserver，直接加载所有图片
                this.loadAllImages();
            }
        }

        // 隐藏加载动画
        this.hideLoader();
    }

    /**
     * 设置 Intersection Observer
     */
    setupObserver() {
        const options = {
            root: null, // 使用视口作为根
            rootMargin: '50px 0px', // 提前 50px 开始加载
            threshold: 0.1 // 10% 可见时触发
        };

        const observer = new IntersectionObserver((entries, observer) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    this.loadImage(entry.target);
                    observer.unobserve(entry.target);
                }
            });
        }, options);

        // 观察每张图片
        this.images.forEach(image => observer.observe(image));
    }

    /**
     * 加载单张图片
     * @param {HTMLImageElement} image - 图片元素
     */
    loadImage(image) {
        // 获取图片源
        const src = image.getAttribute('src');

        // 创建一个新的图片对象来预加载
        const tempImage = new Image();

        tempImage.onload = () => {
            // 图片加载完成后更新显示
            image.src = src;
            image.classList.add('loaded');
        };

        tempImage.onerror = () => {
            // 图片加载失败时的处理
            console.error(`Failed to load image: ${src}`);
            image.classList.add('loaded'); // 仍然标记为已处理，避免一直显示加载状态
        };

        // 开始加载
        tempImage.src = src;
    }

    /**
     * 加载所有图片（不支持 IntersectionObserver 时使用）
     */
    loadAllImages() {
        this.images.forEach(image => this.loadImage(image));
    }

    /**
     * 隐藏页面加载动画
     */
    hideLoader() {
        const loader = document.getElementById('loader');
        if (loader) {
            // 延迟隐藏，确保页面内容已渲染
            setTimeout(() => {
                loader.classList.add('hidden');
            }, 500);
        }
    }
}

/**
 * 地图交互管理器
 * 处理地图上位置标记的交互
 */
class MapManager {
    /**
     * 创建地图管理器
     */
    constructor() {
        // 获取所有地图标记点
        this.mapPoints = document.querySelectorAll('.map-point');

        // 初始化
        this.init();
    }

    /**
     * 初始化地图交互
     */
    init() {
        // 为每个标记点添加交互事件
        this.mapPoints.forEach(point => {
            // 鼠标悬停时显示详情
            point.addEventListener('mouseenter', () => this.showPopup(point));

            // 鼠标离开时隐藏详情
            point.addEventListener('mouseleave', () => this.hidePopup(point));

            // 点击时跳转到作品详情页
            point.addEventListener('click', () => this.navigateToWork(point));
        });
    }

    /**
     * 显示位置弹窗
     * @param {HTMLElement} point - 地图标记点元素
     */
    showPopup(point) {
        const popup = point.nextElementSibling;
        if (popup && popup.classList.contains('location-popup')) {
            popup.style.opacity = '1';
            popup.style.visibility = 'visible';
            popup.style.transform = 'translateY(0)';
        }
    }

    /**
     * 隐藏位置弹窗
     * @param {HTMLElement} point - 地图标记点元素
     */
    hidePopup(point) {
        const popup = point.nextElementSibling;
        if (popup && popup.classList.contains('location-popup')) {
            popup.style.opacity = '0';
            popup.style.visibility = 'hidden';
            popup.style.transform = 'translateY(10px)';
        }
    }

    /**
     * 跳转到作品详情页
     * @param {HTMLElement} point - 地图标记点元素
     */
    navigateToWork(point) {
        const workId = point.getAttribute('data-id');
        if (workId) {
            window.location.href = `detail.html?id=${workId}`;
        }
    }
}

/**
 * 平滑滚动导航
 * 为锚点链接添加平滑滚动效果
 */
class SmoothScroll {
    /**
     * 创建平滑滚动管理器
     */
    constructor() {
        // 初始化
        this.init();
    }

    /**
     * 初始化平滑滚动
     */
    init() {
        // 监听点击事件
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', (e) => this.handleClick(e, anchor));
        });
    }

    /**
     * 处理锚点点击
     * @param {Event} event - 点击事件
     * @param {HTMLElement} anchor - 锚点元素
     */
    handleClick(event, anchor) {
        const href = anchor.getAttribute('href');

        // 如果是有效的锚点
        if (href && href !== '#') {
            const target = document.querySelector(href);
            if (target) {
                event.preventDefault();

                // 平滑滚动到目标位置
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        }
    }
}

/**
 * 页面初始化
 * 当 DOM 完全加载后执行
 */
document.addEventListener('DOMContentLoaded', () => {
    // 初始化主题管理器
    const themeManager = new ThemeManager();

    // 初始化懒加载管理器
    const lazyLoader = new LazyLoader();

    // 初始化平滑滚动
    const smoothScroll = new SmoothScroll();

    // 如果在作品页面，初始化筛选器
    if (document.getElementById('worksGrid')) {
        const workFilter = new WorkFilter();
    }

    // 如果在地图页面，初始化地图交互
    if (document.querySelector('.china-map')) {
        const mapManager = new MapManager();
    }

    // 打印调试信息
    console.log('光影画廊 - 页面初始化完成');
});

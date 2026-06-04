/**
 * 雨滴动画效果模块
 *
 * 功能：实现玻璃上雨滴缓缓下落的视觉效果
 * 适用场景：亮色主题下显示
 *
 * 使用方式：
 *   - 页面加载时自动初始化
 *   - 切换到亮色主题时显示雨滴
 *   - 切换到暗色主题时隐藏雨滴
 */

/**
 * 雨滴配置参数
 */
const RAIN_CONFIG = {
    // 雨滴数量
    dropCount: 80,

    // 雨滴最小长度（像素）
    minHeight: 20,

    // 雨滴最大长度（像素）
    maxHeight: 80,

    // 雨滴最小透明度
    minOpacity: 0.2,

    // 雨滴最大透明度
    maxOpacity: 0.5,

    // 雨滴下落最小速度（秒）
    minDuration: 1.5,

    // 雨滴下落最大速度（秒）
    maxDuration: 3,

    // 雨滴宽度（像素）
    width: 2
};

/**
 * 雨滴类
 * 用于创建和管理单个雨滴元素
 */
class Raindrop {
    /**
     * 创建雨滴实例
     * @param {HTMLElement} container - 雨滴容器元素
     */
    constructor(container) {
        this.container = container;
        this.element = this.createDropElement();
        this.reset();
    }

    /**
     * 创建雨滴DOM元素
     * @returns {HTMLElement} 雨滴元素
     */
    createDropElement() {
        const drop = document.createElement('div');
        drop.className = 'raindrop';

        // 随机化雨滴样式
        const height = this.randomRange(RAIN_CONFIG.minHeight, RAIN_CONFIG.maxHeight);
        const opacity = this.randomRange(RAIN_CONFIG.minOpacity, RAIN_CONFIG.maxOpacity);

        drop.style.height = `${height}px`;
        drop.style.opacity = opacity;
        drop.style.width = `${RAIN_CONFIG.width}px`;
        drop.style.left = `${this.randomRange(0, 100)}%`;

        return drop;
    }

    /**
     * 重置雨滴位置（回到顶部）
     */
    reset() {
        // 随机水平位置
        this.element.style.left = `${this.randomRange(0, 100)}%`;

        // 随机高度和透明度
        const height = this.randomRange(RAIN_CONFIG.minHeight, RAIN_CONFIG.maxHeight);
        const opacity = this.randomRange(RAIN_CONFIG.minOpacity, RAIN_CONFIG.maxOpacity);
        this.element.style.height = `${height}px`;
        this.element.style.opacity = opacity;

        // 随机动画时长
        const duration = this.randomRange(RAIN_CONFIG.minDuration, RAIN_CONFIG.maxDuration);
        this.element.style.animationDuration = `${duration}s`;

        // 重置到顶部
        this.element.style.top = '-100px';
    }

    /**
     * 启动雨滴动画
     */
    start() {
        this.container.appendChild(this.element);
    }

    /**
     * 停止雨滴动画并移除
     */
    stop() {
        if (this.element.parentNode) {
            this.element.parentNode.removeChild(this.element);
        }
    }

    /**
     * 生成指定范围内的随机数
     * @param {number} min - 最小值
     * @param {number} max - 最大值
     * @returns {number} 随机数
     */
    randomRange(min, max) {
        return Math.random() * (max - min) + min;
    }
}

/**
 * 雨滴动画管理器
 * 负责创建、管理和控制所有雨滴
 */
class RainEffect {
    /**
     * 创建雨滴效果管理器
     */
    constructor() {
        // 获取雨滴容器
        this.container = document.getElementById('rainContainer');

        // 雨滴数组
        this.drops = [];

        // 动画是否正在运行
        this.isRunning = false;

        // 初始化雨滴
        this.init();
    }

    /**
     * 初始化雨滴效果
     */
    init() {
        // 如果当前是亮色主题，启动雨滴效果
        if (this.isLightTheme()) {
            this.start();
        }

        // 监听主题切换
        this.observeTheme();
    }

    /**
     * 检查当前是否为亮色主题
     * @returns {boolean} 是否为亮色主题
     */
    isLightTheme() {
        const html = document.documentElement;
        return html.getAttribute('data-theme') === 'light';
    }

    /**
     * 启动雨滴效果
     */
    start() {
        // 如果已经在运行，不重复启动
        if (this.isRunning) return;

        this.isRunning = true;

        // 创建雨滴并启动
        for (let i = 0; i < RAIN_CONFIG.dropCount; i++) {
            const drop = new Raindrop(this.container);

            // 设置延迟启动，实现错落有致的效果
            setTimeout(() => {
                if (this.isRunning) {
                    drop.start();
                    this.setupDropAnimation(drop);
                }
            }, i * 100); // 每100毫秒创建一个雨滴
        }
    }

    /**
     * 设置单个雨滴的动画循环
     * @param {Raindrop} drop - 雨滴实例
     */
    setupDropAnimation(drop) {
        // 监听动画结束事件
        const animationEndHandler = () => {
            if (this.isRunning) {
                // 重置雨滴位置
                drop.reset();

                // 重新触发动画
                // 通过移除和重新添加元素来重置动画
                const parent = drop.element.parentNode;
                if (parent) {
                    drop.element.style.animation = 'none';
                    drop.element.offsetHeight; // 触发重排以重置动画
                    drop.element.style.animation = null;
                }
            }
        };

        drop.element.addEventListener('animationend', animationEndHandler);
    }

    /**
     * 停止雨滴效果
     */
    stop() {
        this.isRunning = false;

        // 移除所有雨滴
        this.drops.forEach(drop => drop.stop());
        this.drops = [];
    }

    /**
     * 切换雨滴效果
     */
    toggle() {
        if (this.isRunning) {
            this.stop();
        } else {
            this.start();
        }
    }

    /**
     * 监听主题切换
     * 当主题切换为亮色时启动雨滴，切换为暗色时停止
     */
    observeTheme() {
        // 观察 html 元素的属性变化
        const observer = new MutationObserver((mutations) => {
            mutations.forEach((mutation) => {
                if (mutation.type === 'attributes' && mutation.attributeName === 'data-theme') {
                    if (this.isLightTheme()) {
                        this.start();
                    } else {
                        this.stop();
                    }
                }
            });
        });

        observer.observe(document.documentElement, {
            attributes: true,
            attributeFilter: ['data-theme']
        });
    }
}

// 页面加载完成后初始化雨滴效果
document.addEventListener('DOMContentLoaded', () => {
    // 延迟初始化，确保 DOM 已完全加载
    setTimeout(() => {
        window.rainEffect = new RainEffect();
    }, 100);
});

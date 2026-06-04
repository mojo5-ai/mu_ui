import React from 'react';

const Header = () => {
  return (
    <div className="bg-white border-b border-gray-200">
      <div className="container mx-auto px-4">
        <div className="flex justify-between items-center py-2">
          <div className="flex items-center space-x-4">
            <a href="#" className="text-primary font-bold text-sm">亲，请登录</a>
            <span className="text-gray-400">|</span>
            <a href="#" className="text-gray-600 text-sm">免费注册</a>
            <span className="text-gray-400">|</span>
            <a href="#" className="text-gray-600 text-sm">我的淘宝</a>
            <span className="text-gray-400">|</span>
            <a href="#" className="text-gray-600 text-sm">购物车</a>
            <span className="text-gray-400">|</span>
            <a href="#" className="text-gray-600 text-sm">收藏夹</a>
            <span className="text-gray-400">|</span>
            <a href="#" className="text-gray-600 text-sm">商品分类</a>
            <span className="text-gray-400">|</span>
            <a href="#" className="text-gray-600 text-sm">商家入驻</a>
            <span className="text-gray-400">|</span>
            <a href="#" className="text-gray-600 text-sm">联系客服</a>
          </div>
          <div className="flex items-center space-x-4">
            <a href="#" className="text-gray-600 text-sm">手机淘宝</a>
            <span className="text-gray-400">|</span>
            <a href="#" className="text-gray-600 text-sm">淘宝直播</a>
            <span className="text-gray-400">|</span>
            <a href="#" className="text-gray-600 text-sm">特色市场</a>
            <span className="text-gray-400">|</span>
            <a href="#" className="text-gray-600 text-sm">网站导航</a>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Header;
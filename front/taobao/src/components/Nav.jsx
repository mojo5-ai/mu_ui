import React from 'react';

const Nav = () => {
  return (
    <div className="bg-white border-b border-gray-200">
      <div className="container mx-auto px-4">
        <div className="flex items-center justify-between py-2">
          <div className="flex items-center space-x-6">
            <a href="#" className="font-bold text-dark hover:text-primary transition-colors">首页</a>
            <a href="#" className="text-dark hover:text-primary transition-colors">聚划算</a>
            <a href="#" className="text-dark hover:text-primary transition-colors">天猫</a>
            <a href="#" className="text-dark hover:text-primary transition-colors">淘宝超市</a>
            <a href="#" className="text-dark hover:text-primary transition-colors">司法拍卖</a>
            <a href="#" className="text-dark hover:text-primary transition-colors">淘宝心选</a>
            <a href="#" className="text-dark hover:text-primary transition-colors">飞猪旅行</a>
            <a href="#" className="text-dark hover:text-primary transition-colors">饿了么</a>
            <a href="#" className="text-dark hover:text-primary transition-colors">更多</a>
          </div>
          <div className="flex items-center space-x-4">
            <a href="#" className="text-primary font-bold">品牌闪购</a>
            <a href="#" className="text-primary font-bold">新品首发</a>
            <a href="#" className="text-primary font-bold">天天特卖</a>
            <a href="#" className="text-primary font-bold">全球购</a>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Nav;
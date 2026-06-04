import React from 'react';

const Footer = () => {
  return (
    <div className="bg-white border-t border-gray-200 py-6">
      <div className="container mx-auto px-4">
        <div className="flex flex-col space-y-4">
          <div className="flex justify-center space-x-6">
            <a href="#" className="text-gray-600 text-sm hover:text-primary">关于我们</a>
            <a href="#" className="text-gray-600 text-sm hover:text-primary">联系我们</a>
            <a href="#" className="text-gray-600 text-sm hover:text-primary">加入我们</a>
            <a href="#" className="text-gray-600 text-sm hover:text-primary">商家入驻</a>
            <a href="#" className="text-gray-600 text-sm hover:text-primary">淘宝大学</a>
            <a href="#" className="text-gray-600 text-sm hover:text-primary">帮助中心</a>
            <a href="#" className="text-gray-600 text-sm hover:text-primary">开放平台</a>
            <a href="#" className="text-gray-600 text-sm hover:text-primary">隐私政策</a>
            <a href="#" className="text-gray-600 text-sm hover:text-primary">知识产权</a>
          </div>
          <div className="text-center text-gray-400 text-xs">
            <p>Copyright © 2003-2026 Taobao.com. All Rights Reserved.</p>
            <p>淘宝网版权所有</p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Footer;
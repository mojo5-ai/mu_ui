import React, { useState } from 'react';

const SearchBar = ({ onSearch }) => {
  const [query, setQuery] = useState('');

  const handleSubmit = (e) => {
    e.preventDefault();
    if (query.trim()) {
      onSearch(query);
    }
  };

  return (
    <div className="bg-primary py-4">
      <div className="container mx-auto px-4">
        <div className="flex items-center">
          <div className="flex-grow max-w-4xl mx-auto">
            <form onSubmit={handleSubmit} className="flex">
              <input
                type="text"
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                placeholder="搜索商品"
                className="flex-grow px-4 py-2 border-2 border-primary rounded-l-md focus:outline-none"
              />
              <button
                type="submit"
                className="bg-secondary text-white px-6 py-2 rounded-r-md font-bold hover:bg-tertiary transition-colors"
              >
                搜索
              </button>
            </form>
            <div className="flex flex-wrap gap-2 mt-2 text-xs text-white">
              <a href="#" className="hover:underline">女装</a>
              <a href="#" className="hover:underline">男装</a>
              <a href="#" className="hover:underline">内衣</a>
              <a href="#" className="hover:underline">运动服</a>
              <a href="#" className="hover:underline">童装</a>
              <a href="#" className="hover:underline">女鞋</a>
              <a href="#" className="hover:underline">男鞋</a>
              <a href="#" className="hover:underline">箱包</a>
              <a href="#" className="hover:underline">配件</a>
              <a href="#" className="hover:underline">手表</a>
              <a href="#" className="hover:underline">珠宝</a>
              <a href="#" className="hover:underline">眼镜</a>
              <a href="#" className="hover:underline">数码</a>
              <a href="#" className="hover:underline">家电</a>
              <a href="#" className="hover:underline">手机</a>
              <a href="#" className="hover:underline">电脑</a>
              <a href="#" className="hover:underline">办公</a>
              <a href="#" className="hover:underline">食品</a>
              <a href="#" className="hover:underline">生鲜</a>
              <a href="#" className="hover:underline">零食</a>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default SearchBar;
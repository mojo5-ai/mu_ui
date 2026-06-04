import React from 'react';

const Category = () => {
  const categories = [
    { name: '女装', icon: '👗' },
    { name: '男装', icon: '👔' },
    { name: '内衣', icon: '👙' },
    { name: '运动服', icon: '🏃' },
    { name: '童装', icon: '👶' },
    { name: '女鞋', icon: '👠' },
    { name: '男鞋', icon: '👞' },
    { name: '箱包', icon: '👜' },
    { name: '配件', icon: '🕶️' },
    { name: '手表', icon: '⌚' },
    { name: '珠宝', icon: '💍' },
    { name: '眼镜', icon: '👓' },
    { name: '数码', icon: '📱' },
    { name: '家电', icon: '📺' },
    { name: '手机', icon: '📱' },
    { name: '电脑', icon: '💻' },
    { name: '办公', icon: '🖨️' },
    { name: '食品', icon: '🍔' },
    { name: '生鲜', icon: '🥩' },
    { name: '零食', icon: '🍪' },
  ];

  return (
    <div className="bg-white py-6">
      <div className="container mx-auto px-4">
        <div className="grid grid-cols-10 gap-4">
          {categories.map((category, index) => (
            <div key={index} className="flex flex-col items-center">
              <div className="text-3xl mb-2">{category.icon}</div>
              <span className="text-sm text-gray-600">{category.name}</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

export default Category;
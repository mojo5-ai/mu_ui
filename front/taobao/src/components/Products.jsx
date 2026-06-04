import React from 'react';

const Products = () => {
  const products = [
    {
      id: 1,
      name: 'Apple iPhone 14 Pro Max',
      price: 8999,
      image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=Apple%20iPhone%2014%20Pro%20Max%20smartphone&image_size=square',
      sales: 12580
    },
    {
      id: 2,
      name: 'Sony WH-1000XM5 头戴式耳机',
      price: 2999,
      image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=Sony%20WH-1000XM5%20headphones&image_size=square',
      sales: 8920
    },
    {
      id: 3,
      name: 'Nike Air Max 270 运动鞋',
      price: 899,
      image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=Nike%20Air%20Max%20270%20sneakers&image_size=square',
      sales: 15600
    },
    {
      id: 4,
      name: 'MacBook Pro 16英寸',
      price: 19999,
      image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=MacBook%20Pro%2016%20inch%20laptop&image_size=square',
      sales: 4320
    },
    {
      id: 5,
      name: 'iPad Pro 12.9英寸',
      price: 8999,
      image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=iPad%20Pro%2012.9%20inch%20tablet&image_size=square',
      sales: 6780
    },
    {
      id: 6,
      name: 'AirPods Pro 2',
      price: 1899,
      image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=AirPods%20Pro%202%20earbuds&image_size=square',
      sales: 23450
    },
    {
      id: 7,
      name: 'Samsung Galaxy S23 Ultra',
      price: 8499,
      image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=Samsung%20Galaxy%20S23%20Ultra%20smartphone&image_size=square',
      sales: 9870
    },
    {
      id: 8,
      name: 'Dyson V15 Detect 吸尘器',
      price: 4999,
      image: 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=Dyson%20V15%20Detect%20vacuum%20cleaner&image_size=square',
      sales: 3450
    }
  ];

  return (
    <div className="container mx-auto px-4 py-6">
      <div className="grid grid-cols-4 gap-6">
        {products.map((product) => (
          <div key={product.id} className="bg-white rounded-lg overflow-hidden shadow-sm hover:shadow-md transition-shadow">
            <div className="h-48 overflow-hidden">
              <img
                src={product.image}
                alt={product.name}
                className="w-full h-full object-cover"
              />
            </div>
            <div className="p-4">
              <h3 className="text-sm text-gray-800 mb-2 line-clamp-2">{product.name}</h3>
              <div className="flex items-center justify-between">
                <span className="text-primary font-bold">¥{product.price}</span>
                <span className="text-gray-400 text-xs">已售{product.sales}件</span>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default Products;
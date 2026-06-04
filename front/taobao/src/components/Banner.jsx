import React, { useState, useEffect } from 'react';

const Banner = () => {
  const [currentSlide, setCurrentSlide] = useState(0);
  const slides = [
    "https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=taobao%20homepage%20banner%20with%20promotional%20products%20and%20vibrant%20colors&image_size=landscape_16_9",
    "https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=taobao%20sale%20banner%20with%20discounts%20and%20shopping%20cart&image_size=landscape_16_9",
    "https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=taobao%20fashion%20banner%20with%20clothing%20and%20accessories&image_size=landscape_16_9",
    "https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=taobao%20electronics%20banner%20with%20phones%20and%20laptops&image_size=landscape_16_9",
  ];

  useEffect(() => {
    const interval = setInterval(() => {
      setCurrentSlide((prev) => (prev + 1) % slides.length);
    }, 3000);
    return () => clearInterval(interval);
  }, [slides.length]);

  const handlePrev = () => {
    setCurrentSlide((prev) => (prev - 1 + slides.length) % slides.length);
  };

  const handleNext = () => {
    setCurrentSlide((prev) => (prev + 1) % slides.length);
  };

  return (
    <div className="relative h-80 overflow-hidden bg-white">
      <div
        className="flex transition-transform duration-500 ease-in-out"
        style={{ transform: `translateX(-${currentSlide * 100}%)` }}
      >
        {slides.map((slide, index) => (
          <div key={index} className="w-full flex-shrink-0">
            <img
              src={slide}
              alt={`Banner ${index + 1}`}
              className="w-full h-full object-cover"
            />
          </div>
        ))}
      </div>
      <button
        onClick={handlePrev}
        className="absolute left-4 top-1/2 transform -translate-y-1/2 bg-white bg-opacity-30 hover:bg-opacity-50 w-10 h-10 rounded-full flex items-center justify-center text-[#E9485F] hover:text-[#E9485F] transition-all"
        aria-label="Previous slide"
      >
        <span className="text-2xl">&lt;</span>
      </button>
      <button
        onClick={handleNext}
        className="absolute right-4 top-1/2 transform -translate-y-1/2 bg-white bg-opacity-30 hover:bg-opacity-50 w-10 h-10 rounded-full flex items-center justify-center text-[#E9485F] hover:text-[#E9485F] transition-all"
        aria-label="Next slide"
      >
        <span className="text-2xl">&gt;</span>
      </button>
      <div className="absolute bottom-4 left-1/2 transform -translate-x-1/2 flex space-x-2">
        {slides.map((_, index) => (
          <button
            key={index}
            onClick={() => setCurrentSlide(index)}
            className={`w-2 h-2 rounded-full ${index === currentSlide ? 'bg-[#E9485F]' : 'bg-gray-300'}`}
          />
        ))}
      </div>
    </div>
  );
};

export default Banner;
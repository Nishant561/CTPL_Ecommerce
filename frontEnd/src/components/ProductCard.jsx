import React, { useState } from 'react'
import Rating from '@mui/material/Rating'
import { HiMiniShoppingCart } from "react-icons/hi2";
import {Link} from "react-router-dom"

function ProductCard({ product }) {
    
    const [itemsCount, setItemCount] = useState(product.items[0]);

    return (
        <>
            <div className='mt-5 pb-2'>
                <div className='relative w-72 p-2 group box-shadow transition-shadow duration-300'>
                    
                    <div className="w-full h-80 overflow-hidden relative">
  <img
    src={itemsCount.productItemImage.productImageUrl}
    alt={product.productTitle}
    className="w-full h-full object-contain transition-all duration-300 hover:scale-105"
  />

  <div className="absolute bottom-2 right-6 flex flex-col h-fit gap-4 justify-end">
    {product.items.map((item) => (
      <div
        key={item.productImageId}
        className={`w-5 h-5 rounded-full cursor-pointer transition-all duration-200 ${
          itemsCount.productItemId === item.productItemId
            ? 'ring-2 ring-offset-2 ring-blue-500'
            : 'ring-2 ring-offset-2 ring-gray-400'
        }`}
        style={{ backgroundColor: item.productItemColor }}
        onClick={() => setItemCount(item)}
        title={item.productItemColor}
      />
    ))}
  </div>
</div>


                    
                    <div className='description w-64 p-2'>
                     
                        

                        <div className='w-full mt-2'>
                            <Link to={`/products/${product.productId}`} className='block max-w-full truncate font-medium cursor-pointer hover:text-yellow-600 transition-colors duration-300'>
                                {product.productTitle}
                            </Link>
                           
                            <p className='text-sm text-gray-500 mt-1'>
                                Color: {itemsCount.productItemColorCode}
                            </p>
                        </div>

                       
                        <div className='mt-2'>
                            <Rating 
                                name='read-only' 
                                value={product.rating.productRate} 
                                readOnly 
                                precision={0.1}
                                size="small"
                            />
                        </div>

                       
                        <div className='flex items-center gap-6 mt-2'>
                            <span className='text-orange-700 font-semibold text-2xl'>
                                ${itemsCount.productItemPrice}
                            </span>
                            <span className='text-gray-500'>
                                {product.rating.productCount}+ Sold
                            </span>
                        </div>

                       
                        {itemsCount.stock < 10 && (
                            <p className='text-red-500 text-xs mt-1'>
                                Only {itemsCount.productItemStock} left in stock!
                            </p>
                        )}
                    </div>

               
                    <div className='absolute bottom-1 right-1 rounded-full p-2 border-gray-400 border cursor-pointer hover:bg-orange-700 hover:border-orange-700 transition-all duration-300 group/cart'>
                        <HiMiniShoppingCart className='text-3xl text-gray-700 group-hover/cart:text-white transition-colors duration-300' />
                    </div>
                </div>
            </div>
        </>
    )
}

export default ProductCard
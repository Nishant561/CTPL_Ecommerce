import axiosInstance from "./axiosInstance";


export const productService ={
    getAllProducts: async({page = 1, size =5} = {})=>{
        const response = await axiosInstance.get('product' , {
            params:{page,size}
        });
        return response.data;
    },

    getAllCategory: async()=>{
        const response = await axiosInstance.get('category')
        return response.data;
    },

    getSingleProduct: async (productId) => {
  if (!productId) throw new Error("Product ID is required");

  try {
    const response = await axiosInstance.get(`product/${productId}`);
    return response.data;
  } catch (error) {
    console.error("Error fetching single product:", error);
    throw error;
  }
}

    
}




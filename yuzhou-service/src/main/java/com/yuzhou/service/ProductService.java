package com.yuzhou.service;

import com.baomidou.mybatisplus.extension.plugins.pagination.Page;
import com.yuzhou.domain.entity.Category;
import com.yuzhou.domain.entity.Product;
import com.yuzhou.service.dto.ProductQueryDTO;

import java.util.List;
import java.util.Map;

public interface ProductService {

    Page<Product> page(ProductQueryDTO query);

    Map<String, Object> detail(Long id);

    List<Category> categoryTree();

    List<Product> recommend(int limit);
}

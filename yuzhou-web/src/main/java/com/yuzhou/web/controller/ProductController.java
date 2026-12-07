package com.yuzhou.web.controller;

import com.baomidou.mybatisplus.extension.plugins.pagination.Page;
import com.yuzhou.common.result.R;
import com.yuzhou.domain.entity.Product;
import com.yuzhou.service.ProductService;
import com.yuzhou.service.dto.ProductQueryDTO;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@Tag(name = "商品", description = "商品列表、搜索、详情、推荐")
@RestController
@RequestMapping("/api/products")
@RequiredArgsConstructor
public class ProductController {

    private final ProductService productService;

    @Operation(summary = "商品分页列表（支持类目、关键词、排序）")
    @GetMapping
    public R<Page<Product>> page(ProductQueryDTO query) {
        return R.ok(productService.page(query));
    }

    @Operation(summary = "首页推荐商品")
    @GetMapping("/recommend")
    public R<List<Product>> recommend(@RequestParam(defaultValue = "8") int limit) {
        return R.ok(productService.recommend(limit));
    }

    @Operation(summary = "商品详情（含图片、规格、匠人、溯源批次、评价）")
    @GetMapping("/{id}")
    public R<Map<String, Object>> detail(@PathVariable Long id) {
        return R.ok(productService.detail(id));
    }
}

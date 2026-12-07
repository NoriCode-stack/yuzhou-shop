package com.yuzhou.web.controller;

import com.baomidou.mybatisplus.core.toolkit.Wrappers;
import com.yuzhou.common.result.R;
import com.yuzhou.domain.entity.Category;
import com.yuzhou.domain.mapper.CategoryMapper;
import com.yuzhou.service.ProductService;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@Tag(name = "类目", description = "三大频道与子类目")
@RestController
@RequestMapping("/api/categories")
@RequiredArgsConstructor
public class CategoryController {

    private final ProductService productService;
    private final CategoryMapper categoryMapper;

    @Operation(summary = "一级类目（钧瓷/农特产/道地药材）")
    @GetMapping
    public R<List<Category>> tree() {
        return R.ok(productService.categoryTree());
    }

    @Operation(summary = "按父类目查询子类目")
    @GetMapping("/{parentId}/children")
    public R<List<Category>> children(@PathVariable Long parentId) {
        return R.ok(categoryMapper.selectList(Wrappers.<Category>lambdaQuery()
                .eq(Category::getParentId, parentId)
                .eq(Category::getStatus, 1)
                .orderByAsc(Category::getSort)));
    }
}

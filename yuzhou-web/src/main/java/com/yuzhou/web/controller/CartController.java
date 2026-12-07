package com.yuzhou.web.controller;

import com.yuzhou.common.result.R;
import com.yuzhou.service.CartService;
import com.yuzhou.service.dto.CartItemDTO;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@Tag(name = "购物车", description = "加入、修改、删除、清空")
@RestController
@RequestMapping("/api/cart")
@RequiredArgsConstructor
public class CartController extends BaseController {

    private final CartService cartService;

    @Operation(summary = "我的购物车")
    @GetMapping
    public R<List<Map<String, Object>>> list(@RequestHeader(value = "Authorization", required = false) String token) {
        return R.ok(cartService.list(currentUserId(token)));
    }

    @Operation(summary = "加入购物车")
    @PostMapping
    public R<Void> add(@RequestHeader(value = "Authorization", required = false) String token,
                       @RequestBody @Valid CartItemDTO dto) {
        cartService.add(currentUserId(token), dto);
        return R.ok("已加入购物车", null);
    }

    @Operation(summary = "修改购物车数量")
    @PutMapping("/{id}")
    public R<Void> update(@RequestHeader(value = "Authorization", required = false) String token,
                          @PathVariable Long id,
                          @RequestParam Integer quantity) {
        cartService.updateQuantity(currentUserId(token), id, quantity);
        return R.ok();
    }

    @Operation(summary = "删除购物车条目")
    @DeleteMapping("/{id}")
    public R<Void> remove(@RequestHeader(value = "Authorization", required = false) String token,
                          @PathVariable Long id) {
        cartService.remove(currentUserId(token), id);
        return R.ok();
    }

    @Operation(summary = "清空购物车")
    @DeleteMapping
    public R<Void> clear(@RequestHeader(value = "Authorization", required = false) String token) {
        cartService.clear(currentUserId(token));
        return R.ok();
    }
}

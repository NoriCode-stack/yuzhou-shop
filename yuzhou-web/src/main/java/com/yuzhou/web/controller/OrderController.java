package com.yuzhou.web.controller;

import com.yuzhou.common.result.R;
import com.yuzhou.domain.entity.Orders;
import com.yuzhou.service.OrderService;
import com.yuzhou.service.dto.OrderCreateDTO;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@Tag(name = "订单", description = "下单、支付、取消、查询")
@RestController
@RequestMapping("/api/orders")
@RequiredArgsConstructor
public class OrderController extends BaseController {

    private final OrderService orderService;

    @Operation(summary = "提交订单（来自购物车选中商品）")
    @PostMapping
    public R<Map<String, Object>> create(@RequestHeader(value = "Authorization", required = false) String token,
                                         @RequestBody @Valid OrderCreateDTO dto) {
        return R.ok("下单成功", orderService.create(currentUserId(token), dto));
    }

    @Operation(summary = "我的订单列表，可按状态筛选")
    @GetMapping
    public R<List<Orders>> list(@RequestHeader(value = "Authorization", required = false) String token,
                                @RequestParam(required = false) Integer status) {
        return R.ok(orderService.list(currentUserId(token), status));
    }

    @Operation(summary = "订单详情")
    @GetMapping("/{id}")
    public R<Map<String, Object>> detail(@RequestHeader(value = "Authorization", required = false) String token,
                                         @PathVariable Long id) {
        return R.ok(orderService.detail(currentUserId(token), id));
    }

    @Operation(summary = "模拟支付")
    @PostMapping("/{id}/pay")
    public R<Void> pay(@RequestHeader(value = "Authorization", required = false) String token,
                       @PathVariable Long id) {
        orderService.pay(currentUserId(token), id);
        return R.ok("支付成功", null);
    }

    @Operation(summary = "取消订单")
    @PostMapping("/{id}/cancel")
    public R<Void> cancel(@RequestHeader(value = "Authorization", required = false) String token,
                          @PathVariable Long id) {
        orderService.cancel(currentUserId(token), id);
        return R.ok("订单已取消", null);
    }
}

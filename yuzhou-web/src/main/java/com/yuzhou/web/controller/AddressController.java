package com.yuzhou.web.controller;

import com.yuzhou.common.result.R;
import com.yuzhou.domain.entity.Address;
import com.yuzhou.service.AddressService;
import com.yuzhou.service.dto.AddressDTO;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@Tag(name = "收货地址", description = "地址增删改查与设默认")
@RestController
@RequestMapping("/api/addresses")
@RequiredArgsConstructor
public class AddressController extends BaseController {

    private final AddressService addressService;

    @Operation(summary = "我的地址列表")
    @GetMapping
    public R<List<Address>> list(@RequestHeader(value = "Authorization", required = false) String token) {
        return R.ok(addressService.list(currentUserId(token)));
    }

    @Operation(summary = "新增地址")
    @PostMapping
    public R<Void> save(@RequestHeader(value = "Authorization", required = false) String token,
                        @RequestBody @Valid AddressDTO dto) {
        addressService.save(currentUserId(token), dto);
        return R.ok("地址已保存", null);
    }

    @Operation(summary = "修改地址")
    @PutMapping
    public R<Void> update(@RequestHeader(value = "Authorization", required = false) String token,
                          @RequestBody @Valid AddressDTO dto) {
        addressService.update(currentUserId(token), dto);
        return R.ok("地址已更新", null);
    }

    @Operation(summary = "删除地址")
    @DeleteMapping("/{id}")
    public R<Void> remove(@RequestHeader(value = "Authorization", required = false) String token,
                          @PathVariable Long id) {
        addressService.remove(currentUserId(token), id);
        return R.ok();
    }

    @Operation(summary = "设为默认地址")
    @PutMapping("/{id}/default")
    public R<Void> setDefault(@RequestHeader(value = "Authorization", required = false) String token,
                              @PathVariable Long id) {
        addressService.setDefault(currentUserId(token), id);
        return R.ok();
    }
}

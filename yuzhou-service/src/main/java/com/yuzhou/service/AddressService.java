package com.yuzhou.service;

import com.yuzhou.domain.entity.Address;
import com.yuzhou.service.dto.AddressDTO;

import java.util.List;

public interface AddressService {

    List<Address> list(Long userId);

    void save(Long userId, AddressDTO dto);

    void update(Long userId, AddressDTO dto);

    void remove(Long userId, Long id);

    void setDefault(Long userId, Long id);
}

//
//  K+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias KCoreDataPropertiesSet = NSSet

extension K {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<K> {
        return NSFetchRequest<K>(entityName: "K")
    }


}

extension K : Identifiable {

}

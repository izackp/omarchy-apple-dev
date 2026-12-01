//
//  Z+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias ZCoreDataPropertiesSet = NSSet

extension Z {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<Z> {
        return NSFetchRequest<Z>(entityName: "Z")
    }

    @NSManaged public var c: Café?

}

extension Z : Identifiable {

}

//
//  T+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias TCoreDataPropertiesSet = NSSet

extension T {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<T> {
        return NSFetchRequest<T>(entityName: "T")
    }

    @NSManaged public var x: String?

}

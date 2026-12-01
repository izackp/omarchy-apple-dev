//
//  Base+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias BaseCoreDataPropertiesSet = NSSet

extension Base {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<Base> {
        return NSFetchRequest<Base>(entityName: "Base")
    }

    @NSManaged public var uid: UUID?
    @NSManaged public var created: TimeInterval

}

extension Base : Identifiable {

}
